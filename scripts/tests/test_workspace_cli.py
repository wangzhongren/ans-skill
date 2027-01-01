"""Independent, offline acceptance of the public workspace and task CLIs."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import parse_qs, urlsplit

if __package__:
    from . import test_role_authority_flow as flow
else:
    import test_role_authority_flow as flow


BUILTINS = ['project-map', 'whiteboard', 'members', 'tasks', 'audit']

# Intercept only the desktop handoff. The subprocess still parses the real CLI,
# builds the site, computes the URL and handles browser-launch failure itself.
OPEN_PROBE = """
import json, runpy, sys, webbrowser
from pathlib import Path
sys.argv.pop(0)
success = sys.argv.pop(0) == 'yes'
sys.path.insert(0, str(Path(sys.argv[0]).parent))
calls = []
def capture(url, *args, **kwargs):
    calls.append(url)
    return success
webbrowser.open = webbrowser.open_new = webbrowser.open_new_tab = capture
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    print(json.dumps(calls), file=sys.stderr)
"""


class WorkspaceCLIFlowTests(flow.TaskCLIProject):
    def setUp(self):
        super().setUp()
        self.site = self.root / 'docs/workspace'
        self.index = self.site / 'index.html'
        self.secrets = [self.scheduler, self.acceptance]

    def team(self):
        self.leader = self.workspace('init-team')['leaderToken']
        self.secrets.append(self.leader)

    def public(self, content):
        for secret in self.secrets:
            for value in (secret.encode(), flow.digest(secret.encode()).encode()):
                self.assertFalse(value in content, 'A private fixture value or its hash was published')

    def workspace(self, command, payload=None, *, code=0, browser=True):
        opening = command in ('open-workspace', 'open-page')
        argv = [sys.executable, '-B']
        if opening:
            argv += ['-c', OPEN_PROBE, 'yes' if browser else 'no']
        argv += [str(flow.CLI), '--root', str(self.root), command, '--request', '-']
        proc = subprocess.run(argv, cwd=flow.REPO, capture_output=True, timeout=25,
                              input=json.dumps(payload or {}, ensure_ascii=False).encode())
        self.public(proc.stdout + proc.stderr)
        self.assertEqual(proc.returncode, code, f'{command} returned {proc.returncode}')
        response = json.loads(proc.stdout)
        if opening:
            calls = json.loads(proc.stderr.splitlines()[-1])
            if response['status'] == 'rejected':
                self.assertEqual(calls, [])
            else:
                self.assertEqual(calls, [response['url']])
                self.assertIs(response['opened'], browser)
                self.assertEqual(response['url'].split('#')[0], self.index.as_uri())
        if code == 2:
            self.assertEqual(response['status'], 'rejected' if browser else 'open-failed')
        return response

    def manage(self, command, **payload):
        return self.workspace(command, dict(leaderToken=self.leader, **payload))

    def project_hashes(self):
        return {path.relative_to(self.root).as_posix(): flow.digest(path.read_bytes())
                for path in self.root.rglob('*') if path.is_file()
                and path != self.transcript and path.name != '.lock'}

    def deny(self, command, **payload):
        before = self.project_hashes()
        self.workspace(command, payload, code=2)
        self.assertEqual(before, self.project_hashes(), 'Rejected command modified the project')

    def model(self):
        source = self.index.read_bytes()
        self.public(source)
        match = re.search(rb'<script\b[^>]*\bid=["\']workspace-data["\'][^>]*>(.*?)</script>', source, re.S)
        self.assertIsNotNone(match, 'Missing inline workspace data')
        return json.loads(match[1])

    def page(self, page_id, name='data.json'):
        return json.loads((self.site / 'pages' / page_id / name).read_bytes())

    def menu(self):
        return json.loads((self.site / 'menu.json').read_bytes())['menu']

    def test_offline_build_and_open(self):
        self.assertFalse((self.root / '.ans/project.json').exists())
        created = self.workspace('init-workspace')
        self.assertEqual(created['workspace'], 'docs/workspace/index.html')
        self.assertEqual([item['pageId'] for item in created['menu']], BUILTINS)
        self.assertEqual([item['order'] for item in created['menu']], [10, 20, 30, 40, 50])
        self.assertTrue(all(item['builtin'] for item in created['menu']))
        self.assertEqual(self.menu(), created['menu'])
        self.assertEqual(self.workspace('list-pages')['menu'], self.menu())
        for page_id in BUILTINS:
            with self.subTest(page=page_id):
                self.assertEqual(self.page(page_id, 'page.json')['pageId'], page_id)
                link = (self.site / 'pages' / page_id / 'index.html').read_text(encoding='utf-8')
                self.assertIn('#pageId=' + page_id, link)
                self.assertIsInstance(self.page(page_id), dict)
        self.assertEqual(self.page('tasks')['tasks'], [])
        # A general discussion board is available even before the first task.
        self.assertEqual([board['taskId'] for board in self.page('whiteboard')['boards']], [None])
        self.index.unlink()
        self.workspace('build-workspace')
        self.assertEqual(self.model()['menu'], self.menu())
        source = self.index.read_text(encoding='utf-8')
        self.assertNotRegex(source, r'__WORKSPACE_(?:JSON|CSS|JS)__')
        self.assertNotRegex(source, r'(?i)<(?:script|link)\s[^>]*(?:src|href)=["\'](?:https?:)?//')
        self.workspace('open-workspace')
        fallback = self.workspace('open-workspace', code=2, browser=False)
        self.assertTrue(fallback['url'].startswith('file:'))
        route = {'pageId': 'project-map', 'path': 'src/查询 & 保存.py'}
        result = self.workspace('open-page', route)
        self.assertEqual(parse_qs(urlsplit(result['url']).fragment), {k: [v] for k, v in route.items()})
        self.deny('open-page', pageId='unknown')
        self.assertFalse((self.root / '.ans/project.json').exists())

    def test_page_lifecycle_and_menu(self):
        self.team()
        self.workspace('init-workspace')
        self.manage('create-page', pageId='milestones', title='里程碑', data={'version': 1})
        self.manage('create-page', pageId='review', title='评审', html='<p>第一版</p>', data=[1])
        diagram = {'nodes': [{'id': 'a'}, {'id': 'b'}], 'edges': [['a', 'b']]}
        self.manage('create-page', pageId='diagram', title='架构', template='architecture', data=diagram)
        self.manage('update-page', pageId='review', title='设计评审', html='<p>新版</p>')
        self.assertEqual(self.page('review'), [1])
        self.manage('update-page-data', pageId='review', data=[{'结论': '待复核'}])
        self.manage('update-page-data', pageId='milestones', data={'version': 2})
        changes = [{'pageId': 'milestones', 'order': 5, 'group': '评审', 'title': '交付计划'},
                   {'pageId': 'review', 'order': 6, 'group': '评审'},
                   {'pageId': 'audit', 'order': 7, 'group': '评审'}]
        self.manage('update-menu', items=changes)
        for command in ('init-workspace', 'build-workspace', 'open-workspace', 'list-pages'):
            result = self.workspace(command)
            self.assertEqual(result['menu'], self.menu())
            self.assertEqual([item['pageId'] for item in self.menu()[:3]], ['milestones', 'review', 'audit'])
            self.assertEqual([item['group'] for item in self.menu()[:3]], ['评审'] * 3)
            self.assertEqual([item['title'] for item in self.menu()[:2]], ['交付计划', '设计评审'])
            pages = self.model()['pages']
            self.assertEqual(pages['diagram']['template'], 'architecture')
            self.assertEqual(pages['diagram']['data'], diagram)
            self.assertEqual(pages['review']['html'], '<p>新版</p>')
            self.assertEqual(pages['review']['data'], [{'结论': '待复核'}])
            self.assertEqual(self.page('review', 'page.json')['html'], '<p>新版</p>')
            self.assertEqual(self.page('review'), pages['review']['data'])
            self.assertEqual(self.page('milestones'), {'version': 2})
        self.assertIn('#pageId=review', self.workspace('open-page', {'pageId': 'review'})['url'])
        self.manage('remove-page', pageId='review')
        self.workspace('build-workspace')
        self.assertFalse((self.site / 'pages/review').exists())
        self.assertNotIn('review', self.model()['pages'])
        self.assertNotIn('review', [item['pageId'] for item in self.menu()])
        self.assertEqual(self.page('milestones'), {'version': 2})
        self.deny('open-page', pageId='review')

    def test_leader_authorization_and_page_boundaries(self):
        self.workspace('init-workspace')
        self.deny('create-page', pageId='planning', title='项目计划', leaderToken=self.scheduler)
        self.team()
        self.manage('create-page', pageId='planning', title='项目计划', data={'phase': 1})
        operations = [
            ('create-page', dict(pageId='new', title='新页面')),
            ('update-page', dict(pageId='planning', title='新标题')),
            ('update-page-data', dict(pageId='planning', data={'phase': 2})),
            ('update-menu', dict(items=[{'pageId': 'planning', 'order': 1}])),
            ('remove-page', dict(pageId='planning')),
        ]
        for command, request in operations:
            with self.subTest(command=command):
                self.deny(command, **request)
                self.deny(command, leaderToken=self.scheduler, **request)
        for command, request in operations:
            with self.subTest(builtin=command):
                if command == 'update-menu':
                    request = {'items': [{'pageId': 'planning', 'order': 1},
                                         {'pageId': 'tasks', 'title': '越权改名'}]}
                else:
                    request = dict(request, pageId='tasks')
                self.deny(command, leaderToken=self.leader, **request)
        for page in ('planning', '../escape', '..\\escape', 'a/b', 'C:/escape', 'CON'):
            with self.subTest(page=page):
                self.deny('create-page', pageId=page, title='冲突或越界', leaderToken=self.leader)
        self.deny('update-page', pageId='planning', path='src/a.txt', leaderToken=self.leader)
        self.deny('update-page-data', pageId='planning', data='invalid', leaderToken=self.leader)
        self.deny('update-page-data', pageId='planning', leaderToken=self.leader,
                  data={'notes': [{'schedulerToken': self.scheduler}]})
        self.deny('update-page-data', pageId='planning', leaderToken=self.leader, data={'text': self.leader})
        self.deny('open-page', pageId='../escape')
        self.deny('open-page', pageId='project-map', path='../escape.md')
        self.assertEqual(self.page('planning'), {'phase': 1})

    def test_foreign_files_and_workspace_links_are_protected(self):
        self.team()
        self.put('docs/workspace/index.html', 'hand-written content')
        self.deny('init-workspace')
        self.index.unlink()
        self.site.rmdir()
        with tempfile.TemporaryDirectory() as temp:
            outside = Path(temp)
            with flow.link_fixture(self.site, outside):
                self.workspace('build-workspace', code=2)
                self.assertEqual(list(outside.iterdir()), [])
        self.workspace('init-workspace')
        self.put('docs/workspace/pages/foreign/data.json', 'hand-written data')
        self.deny('create-page', leaderToken=self.leader, pageId='foreign', title='外部资料')
        self.manage('create-page', pageId='notes', title='备注')
        private = self.put('docs/workspace/pages/notes/private.txt', 'unmanaged file')
        self.manage('remove-page', pageId='notes')
        self.assertEqual(list(private.parent.iterdir()), [private])
        self.assertEqual(private.read_bytes(), b'unmanaged file')
        self.assertNotIn('notes', [item['pageId'] for item in self.menu()])
        self.manage('create-page', pageId='custom', title='手动修改保护')
        self.put('docs/workspace/pages/custom/data.json', '{"edited": true}')
        self.deny('build-workspace')

    def test_damaged_task_and_data_isolation(self):
        self.team()
        self.initialize()
        damaged = self.record
        self.task = self.plan['taskId'] = 'intact'
        self.initialize()
        damaged.write_bytes(damaged.read_bytes() + b'\ninvalid event tail: ' + self.leader.encode())
        broken = flow.digest(damaged.read_bytes())
        self.put('docs/scheduling/notes.md', 'Ordinary project documentation')
        self.workspace('init-workspace')
        payload = '</script><div id="unsafe-demo">raw text & 引号</div>'
        self.manage('create-page', pageId='preview', title='预览', html=payload, data={'text': payload})
        self.workspace('build-workspace')
        self.assertEqual(flow.digest(damaged.read_bytes()), broken)
        self.assertEqual([row['taskId'] for row in self.page('tasks')['tasks']], ['intact'])
        issues = json.dumps(self.page('audit')['issues'])
        self.assertIn('qa-task', issues)
        self.assertNotIn('notes.md', issues)
        for path in self.site.rglob('*'):
            if path.is_file():
                self.public(path.read_bytes())
        self.assertFalse(payload.encode() in self.index.read_bytes(), 'Custom markup escaped the JSON container')
        preview = self.model()['pages']['preview']
        self.assertEqual(preview['html'], payload)
        self.assertEqual(preview['data'], {'text': payload})

    def member(self, paths):
        prefix = 'role-cards/developer/'
        self.put(prefix + 'boundary.md', '# Section 1\n' +
                 ''.join('| file | `' + path + '` | owner |\n' for path in paths))
        self.config['roles']['developer']['writeFiles'] = paths
        self.put(prefix + 'member.json', json.dumps({
            'roleId': 'developer', 'roleName': 'developer',
            'modules': [{'moduleId': 'draft', 'moduleName': '草稿', 'writeSet': paths,
                         'features': [{'featureId': 'save', 'featureName': '保存草稿',
                                       'coreFiles': [{'path': paths[0], 'type': 'entry', 'purpose': '保存入口'}]}]}]}))
        self.plan['nodes'][0].update(moduleId='draft', featureId='save')

    def test_workspace_refuses_a_module_write_target(self):
        self.team()
        self.workspace('init-workspace')
        self.member(['src/a.txt', 'docs/workspace/pages/busy/data.json'])
        self.deny('create-page', leaderToken=self.leader, pageId='busy', title='已有模块负责')

    def test_workspace_respects_a_previously_reserved_task_file(self):
        self.team()
        self.workspace('init-workspace')
        target = 'docs/workspace/pages/protected/data.json'
        self.config['roles']['developer']['writeFiles'] = [target]
        boundary = 'role-cards/developer/boundary.md'
        self.put(boundary, '# Section 1\n| file | `' + target + '` | owner |\n')
        self.plan['nodes'][0]['writeSet'] = [target]
        self.plan['nodes'][-1]['readSet'][0] = target
        self.initialize(accept=False)
        # A later configuration change must not erase the original task's reservation.
        self.config['roles']['developer']['writeFiles'] = ['src/a.txt']
        self.put(boundary, '# Section 1\n| file | `src/a.txt` | owner |\n')
        self.put('.ans/project.json', json.dumps(self.config))
        self.deny('create-page', leaderToken=self.leader, pageId='protected', title='原任务负责')
        self.assertFalse((self.root / target).exists())

    def test_task_activity_queue_briefing_and_audit(self):
        self.team()
        self.member(['src/a.txt', 'src/second.txt'])
        self.put('src/second.txt', 'second task output')
        self.put('src/unassigned.py', 'unowned fixture')
        self.initialize()
        assignment = self.dispatch()
        self.secrets.append(assignment['token'])
        active_task = self.task
        self.task = self.plan['taskId'] = 'second'
        self.plan['nodes'][0]['writeSet'] = ['src/second.txt']
        self.plan['nodes'][-1]['readSet'][0] = 'src/second.txt'
        self.initialize()
        queued = self.cli('dispatch', {'schedulerToken': self.scheduler, 'nodeId': 'a'})
        self.assertEqual(queued['status'], 'queued')
        standalone = self.workspace('project-map')
        self.assertTrue((self.root / standalone['map']).is_file())
        before = self.project_hashes()
        self.workspace('init-workspace')
        self.workspace('build-workspace')
        route = {'pageId': 'whiteboard', 'taskId': active_task, 'planRevision': 1}
        self.deny('open-page', **dict(route, planRevision=99))
        opened = self.workspace('open-page', route)
        self.assertEqual(parse_qs(urlsplit(opened['url']).fragment), {k: [str(v)] for k, v in route.items()})
        after = {k: v for k, v in self.project_hashes().items() if not k.startswith('docs/workspace/')}
        self.assertEqual(after, before, 'Opening the workspace changed project inputs or task records')
        tasks = {item['taskId']: item for item in self.page('tasks')['tasks']}
        self.assertEqual(set(tasks), {active_task, 'second'})
        self.assertTrue(tasks[active_task]['nodes'][0]['active'])
        self.assertFalse(tasks['second']['nodes'][0]['active'])
        self.assertEqual(tasks[active_task]['nodes'][0]['writeSet'], ['src/a.txt'])
        self.assertEqual(tasks['second']['nodes'][0]['writeSet'], ['src/second.txt'])
        members = self.page('members')['members']
        member = next(item for item in members if item['roleId'] == 'developer')
        self.assertEqual(member['workerId'], assignment['workerId'])
        self.assertEqual(member['active']['taskId'], active_task)
        self.assertEqual([(q['taskId'], q['position']) for q in member['queue']], [('second', 1)])
        boards = self.page('whiteboard')['boards']
        self.assertCountEqual([item['taskId'] for item in boards], [None, active_task, 'second'])
        for board in boards:
            if board['taskId']:
                self.assertEqual(board['board']['problem'], 'Fixture needs independent checks')
                self.assertEqual(board['planRevision'], 1)
        audit = self.page('audit')['issues']
        self.assertIn(('unowned-file', 'src/unassigned.py'), [(i['code'], i.get('path')) for i in audit])
        file = next(item for item in self.page('project-map')['files'] if item['path'] == 'src/a.txt')
        self.assertEqual(file['features'][0]['featureId'], 'save')
        model = self.model()
        self.assertEqual(model['members'], members)
        self.assertEqual(model['tasks'], list(tasks.values()))
        for path in self.site.rglob('*'):
            if path.is_file():
                self.public(path.read_bytes())
        self.assertTrue(self.snapshot()['whiteboardCurrent'])
        self.task = active_task
        self.assertTrue(self.snapshot()['whiteboardCurrent'])
        self.ready(assignment)
        self.assertEqual(self.verify()['nextQueued']['taskId'], 'second')
        self.workspace('build-workspace')
        refreshed = next(row for row in self.page('members')['members'] if row['roleId'] == 'developer')
        self.assertIsNone(refreshed['active'])
        self.assertEqual(refreshed['queue'][0]['taskId'], 'second')
        current = next(row for row in self.page('tasks')['tasks'] if row['taskId'] == active_task)
        self.assertTrue(current['nodes'][0]['currentAcceptanceValid'])
        self.put('src/a.txt', 'changed after independent acceptance')
        self.workspace('build-workspace')
        stale = next(row for row in self.page('tasks')['tasks'] if row['taskId'] == active_task)
        self.assertFalse(stale['nodes'][0]['currentAcceptanceValid'])


if __name__ == '__main__':
    unittest.main()
