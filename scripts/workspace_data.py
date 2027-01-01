"""Read-only workspace views. Do not serialize task bundles, role configurations or HTML from disk."""
import re

from agent_dispatch import project_agents
from coordination_store import Store, looks_like_task_page, read_task_page, safe, task_id_valid
from personnel import source_roots
import project_map
import team
from team import require
import whiteboard


INVALID = (ValueError, OSError, TypeError, KeyError, IndexError, AttributeError)
BOARD_DIR = 'docs/communication/whiteboards'
BOARD_NAME = re.compile(r'([A-Za-z0-9_-]+)-r([1-9][0-9]*)\.html')


def issue(issues, code, text, **location):
    issues.append(dict(severity='warning', code=code, message=text, **location))


def strings(value):
    require(isinstance(value, list) and all(isinstance(p, str) for p in value), 'Invalid task list')
    return value


def task_view(root, bundle, status):
    """Only return display fields. In particular, exclude reports, commands, approvals and credentials."""
    plan, state = bundle['plan'], bundle['state']
    current = status(root, bundle)['state']
    latest = {n['nodeId']: n for n in current['nodes']}
    nodes = []
    for planned in plan['nodes']:
        saved = latest[planned['nodeId']]
        fields = {k: planned[k] for k in ('nodeId', 'roleId', *team.IDENTITY) if k in planned}
        fields.update(status=saved['status'], attemptId=saved.get('attemptId'), workerId=saved.get('workerId'))
        require(all(v is None or isinstance(v, str) for v in fields.values()), 'Invalid task identity')
        nodes.append(dict(fields, active=saved.get('active') is True, writeSet=strings(planned['writeSet']),
                          dependsOn=strings(planned.get('dependsOn', [])),
                          currentAcceptanceValid=saved.get('currentAcceptanceValid') is True))
    require(type(plan['planRevision']) is int and all(isinstance(plan[k]['version'], str)
            for k in ('requirement', 'design')), 'Invalid task version')
    return dict(taskId=plan['taskId'], planRevision=plan['planRevision'], nodes=nodes,
                requirement=plan['requirement']['version'], design=plan['design']['version'],
                recordedTaskComplete=state.get('taskComplete') is True,
                taskComplete=current.get('taskComplete') is True,
                whiteboardCurrent=current.get('whiteboardCurrent') is True)


def reserve_task(bundle, reserved):
    active = {n['nodeId'] for n in bundle['state']['nodes'] if n.get('active')}
    for node in bundle['plan']['nodes']:
        reserved.update(strings(node['writeSet']))
        if node['nodeId'] in active:
            reserved.update(strings(node.get('readSet', [])))


def read_tasks(root, status, issues, reserved):
    """Use a single verified snapshot for the queue, occupancy, and task views."""
    records, tasks = [], []
    try:
        folder = safe(root, 'docs/scheduling')
        entries = sorted(folder.iterdir()) if folder.is_dir() else []
    except INVALID:
        issue(issues, 'unreadable-tasks', '无法读取调度目录，任务与组员状态可能不完整。')
        return records, tasks
    for entry in entries:
        path = entry.relative_to(root).as_posix()
        try:
            target = safe(root, path)
            if target.is_file() and target.suffix == '.md' and looks_like_task_page(target):
                require(task_id_valid(target.stem) and target.stat().st_nlink == 1, 'Invalid task file')
                bundle, _ = read_task_page(target, target.stem)
                reserve_task(bundle, reserved)
                tasks.append(task_view(root, bundle, status))
                records.append(bundle)
            elif target.is_dir() and safe(root, path+'/state.json').is_file():
                # Old JSON directories cannot provide verified task identities.
                legacy = Store(root, target.name).load()
                reserve_task(legacy, reserved)
                issue(issues, 'legacy-task', '旧版任务缺少可校验的事件记录，未纳入看板。', path=path)
        except INVALID:
            issue(issues, 'invalid-task', '无法核验任务记录，已跳过。任务与组员状态可能不完整。',
                  taskId=entry.stem, path=path)
    return records, tasks


def member_views(root, members, records, issues):
    result = []
    for member in members:
        try:
            view = project_agents(root, member['roleId'], records=records)
            row = dict(member, workerId=view.worker_id, active=view.active, queue=view.queue, agentAction=view.action)
        except INVALID:
            issue(issues, 'agent-conflict', '组员绑定或排队记录冲突，请核对调度记录。', roleId=member['roleId'])
            row = dict(member, workerId=None, active=None, queue=[], agentAction='unknown')
        result.append(row)
    return result


def board_data(root, path, task, revision):
    """Parse only the known public board fields. Never reuse an old page's scripts or markup."""
    raw, saved = whiteboard.read_page(safe(root, path))
    require(raw == whiteboard.page(saved), 'The original whiteboard was modified')
    require(saved.get('taskId') == task and saved.get('planRevision') == revision, 'Wrong whiteboard version')
    fields = {key: value for key, value in saved['board'].items() if value != ''}
    # The flow used for a historical briefing may have been renamed or archived.
    flow = fields.pop('flowId', None)
    board = whiteboard.normalize(fields, [], bool(task))
    if flow is not None:
        board['flowId'] = whiteboard.text(flow)
    data = dict(project=root.name, board=board, planHash=bool(task))
    if task:
        require(bool(saved.get('planHash')) and all(isinstance(saved[k], str) for k in ('requirement', 'design')),
                'Invalid task whiteboard')
        data.update(taskId=task, planRevision=revision, requirement=saved['requirement'], design=saved['design'])
    return data


def collect_boards(root, issues):
    items = []
    try:
        folder = safe(root, BOARD_DIR)
        if folder.is_dir():
            for path in sorted(folder.iterdir()):
                match = BOARD_NAME.fullmatch(path.name)
                if match:
                    items.append((match[1], int(match[2]), path.relative_to(root).as_posix()))
    except INVALID:
        issue(issues, 'unreadable-boards', '无法读取任务白板目录。')
    items.sort(key=lambda item: (item[0], -item[1]))
    items.insert(0, (None, None, whiteboard.output_path(None)))
    boards, sources = [], []
    for task, revision, path in items:
        try:
            if task or safe(root, path).exists():
                data = board_data(root, path, task, revision)
            else:
                data = None
        except INVALID:
            issue(issues, 'invalid-whiteboard', '白板格式或版本无法核验，已跳过原页面。', path=path)
            if task:
                continue
            data = None
        if not data:
            data = dict(project=root.name, board=whiteboard.normalize({}, [], False), planHash=None)
        meta = dict(taskId=task, planRevision=revision, title=data['board']['title'])
        rendered = whiteboard.page(data).decode('utf-8')
        if not task:
            rendered = rendered.replace("'ans-whiteboard:'+location.pathname",
                                        "'ans-whiteboard:'+document.baseURI.split('#')[0]+'#discussion'", 1)
        boards.append(dict(meta, html=rendered))
        sources.append(dict(meta, board=data['board']))
    return boards, sources


def collect_workspace(root, status):
    config = team.project_config(root)
    sources = source_roots(config)
    require(all(not {'', '.', '..'} & set(path.split('/')) for path in sources), 'Invalid source root')
    require(not {'docs', 'docs/workspace'} & sources, 'Workspace belongs to a source root')
    graph = project_map.build_map(root, [], exclude_workspace=True)
    issues = list(graph['issues'])
    reserved = {f['path'] for f in graph['files'] if f['owners']}
    reserved.update(path+'/' for path in sources)
    for member in graph['members']:
        reserved.update(member.get('scopes', []))
        if member.get('invalid') and safe(root, member['boundary']).is_file():
            reserved.update(team.boundary_paths(root, member['boundary']))
    roles = config.get('roles', {})
    if not isinstance(roles, dict):
        issue(issues, 'invalid-workspace-config', '项目配置无法核验，请检查组员写入范围。')
        roles = {}
    for role_id, role in roles.items():
        files = role.get('writeFiles', []) if isinstance(role, dict) else None
        # A malformed entry must not discard any other role's or sibling path's reservation.
        if not isinstance(files, list) or not all(isinstance(p, str) for p in files):
            issue(issues, 'invalid-workspace-config', '组员写集格式有误，已保留可识别的文件。', roleId=role_id)
            files = files if isinstance(files, list) else [files]
        reserved.update(p for p in files if isinstance(p, str))
    records, tasks = read_tasks(root, status, issues, reserved)
    members = member_views(root, graph['members'], records, issues)
    boards, sources = collect_boards(root, issues)
    model = dict(project=root.name, map=graph, mapHtml=project_map.render_map(graph, workspace=True),
                 members=members, tasks=tasks, issues=issues, boards=boards)
    contents = {'project-map': graph, 'whiteboard': {'boards': sources}, 'members': {'members': members},
                'tasks': {'tasks': tasks}, 'audit': {'issues': issues}}
    return model, contents, reserved
