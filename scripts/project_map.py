"""Project audit from current ANS cards. No task store, credentials or source reads."""
import json
import os
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote
import webbrowser

from coordination_store import Rejected, atomic, safe
from personnel import conflicts
import team

OUTPUT = 'docs/project-map.html'
MARKER = '<!doctype html>\n<!-- ANS project-map v1 -->'
TEMPLATE = Path(__file__).resolve().parents[1]/'assets/project-map/index.html'
DEFAULT_ROOTS = ('src', 'scripts', 'tests')
SKIP = {'node_modules', '__pycache__', 'vendor', 'dist', 'build', 'target', 'venv'}
LOCATION_ERRORS = (ValueError, OSError, TypeError, KeyError)
CORE_ERRORS = {
    'invalid-core-file': '需要填写文件路径、类型和职责，函数或章节可选。',
    'unsafe-core-file': '路径须为项目内可公开的精确文件，不能使用链接或私有路径。',
    'outside-core-write-set': '文件不在本模块写集内。引用其他模块的文件时请标为只读依赖。',
    'duplicate-core-file': '同一功能已登记该文件的同一函数或章节。',
}


def local_path(root, path):
    """Limit report links and extra scan roots to public project paths."""
    file = safe(root, path)
    team.require(file.relative_to(root).as_posix() == path and
                 not any(part.casefold() in {'.ans', '.git'} for part in path.split('/')),
                 'Invalid audit path')
    return file


def source_files(root, folders, report):
    """Enumerate names only. Never follow a linked directory or walk a private store."""
    def inaccessible(_):
        report('warning', 'unreadable-source', '部分源码目录无法读取，扫描范围不完整。')

    for folder in folders:
        for directory, children, files in os.walk(root/folder, onerror=inaccessible):
            current = Path(directory)
            allowed = []
            for name in children:
                if name.startswith('.') or name in SKIP:
                    continue
                try:
                    local_path(root, (current/name).relative_to(root).as_posix())
                    allowed.append(name)
                except LOCATION_ERRORS:
                    inaccessible(None)
            children[:] = sorted(allowed)
            for name in sorted(files):
                if name.startswith('.') or name.endswith(('.pyc', '.pyo')):
                    continue
                file = current/name
                if not file.is_symlink() and file.is_file():
                    yield file.relative_to(root).as_posix()


def navigation(root, path):
    """Read the two feature-map formats emitted by the tool and the migrated cards."""
    links = {}
    module = None
    for line in local_path(root, path).read_text(encoding='utf-8-sig').splitlines():
        header = re.match(r'^## .*?`([\w-]+)`', line)
        if line.startswith('## '):
            module = header[1] if header else None
        item = re.match(r'^(?:\|\s*|-\s*)\[([^\]]+)\]\(([^)]+)\)\s+\(?`([\w-]+)`', line)
        if module and item:
            target = unquote(item[2].split('#')[0])
            if target.startswith('/') or ':' in target or '\\' in target:
                continue
            path_to_file = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
            links[module, item[3]] = (item[1], path_to_file)
    return links


def feature_location(row, module, feature):
    location = dict(roleId=row['roleId'], moduleId=module['moduleId'], featureId=feature['featureId'])
    if 'flowId' in feature:
        location['flowId'] = feature['flowId']
    return location


def audit_core_files(root, row, module, feature, report):
    """Keep usable rows without publishing rejected paths or arbitrary metadata."""
    location = feature_location(row, module, feature)
    if 'coreFiles' not in feature:
        report('warning', 'missing-core-files', '该功能尚未登记核心文件表。', path=row['manifest'], **location)
        return
    items = feature['coreFiles']
    valid = feature['coreFiles'] = []
    if not isinstance(items, list) or not items:
        report('error', 'invalid-core-files', '核心文件表必须是非空数组。', path=row['manifest'], **location)
    else:
        seen = set()
        for index, item in enumerate(items, 1):
            try:
                team.validate_core_file(root, module, item, seen)
            except LOCATION_ERRORS as exc:
                code = exc.code if isinstance(exc, team.CoreFileError) else 'unsafe-core-file'
                # Only these errors occur after the path passed safety checks.
                path = item['path'] if code in ('outside-core-write-set', 'duplicate-core-file') else row['manifest']
                report('error', code, f'核心文件表第 {index} 行，'+CORE_ERRORS[code],
                       path=path, coreRow=index, **location)
            else:
                valid.append(item)
        if len(valid) == len(items):
            return
    feature['coreFilesInvalid'] = True
    row['invalid'] = True


def member_row(root, role, config, report):
    card = role['card']
    folder = posixpath.dirname(card)
    boundary = role['boundary']
    identity = team.card_identity(local_path(root, card))
    rid = team.label(role.get('roleId', identity['roleId']), 'roleId')
    # Historical headings may contain Markdown punctuation. They are display text only.
    name = role.get('roleName', identity['roleName'])
    team.require(isinstance(name, str) and name.strip(), 'Invalid roleName')
    row = dict(roleId=rid, roleName=name, card=card, boundary=boundary, modules=[], legacy=False)
    if not local_path(root, boundary).is_file():
        report('error', 'missing-boundary', '找不到角色边界。', roleId=rid, path=boundary)
        scopes = set()
    else:
        scopes = team.boundary_paths(root, boundary)
    nav = posixpath.join(folder, 'feature-map.md')
    if local_path(root, nav).is_file():
        row['navigation'] = nav
    else:
        report('warning', 'missing-navigation', '缺少功能导航。', roleId=rid, path=nav)
    try:
        member = team.load_manifest_structure(root, role)
    except LOCATION_ERRORS as exc:
        row['invalid'] = True
        reason = str(exc) if isinstance(exc, Rejected) else '无法读取或解析 member.json。'
        report('error', 'invalid-manifest', reason, roleId=rid, path=team.member_path(role))
        return row, scopes

    if member is None:
        row.update(legacy=True, scopes=sorted(scopes))
        report('warning', 'legacy-card', '旧卡仅有角色边界，无法确定模块与功能点。', roleId=rid, path=card)
        return row, scopes

    row.update(member, manifest=team.member_path(role))
    if member['roleId'] != rid or member['roleName'] != name or (
            'roleId' in role and identity['roleId'] != rid and
            identity['roleId'] != Path(card).parent.name):
        report('error', 'identity-mismatch', '角色卡、登记与清单中的编号或名称不一致。', roleId=rid, path=card)
    if {row['roleId'].casefold(), row['roleName'].casefold()} & team.leaders(config):
        report('error', 'leader-as-member', '组长的调度编号不能用于组员。', roleId=rid, path=card)

    # Audit each write set separately. The file index below reports every owner
    # of a cross-module conflict, including two modules of the same member.
    for module in row['modules']:
        try:
            team.validate_module_writes(root, [module])
        except LOCATION_ERRORS:
            reason = ('模块未声明非空文件写集。' if not module.get('writeSet')
                      else '模块写集格式有误，或包含重复、受保护或无效的文件路径。')
            report('error', 'invalid-write-set', reason, roleId=row['roleId'],
                   moduleId=module['moduleId'], path=row['manifest'])
            row['invalid'] = True
            module['writeSet'] = []

    registry = config.get('roles', {})
    binding = registry.get(rid) if isinstance(registry, dict) else None
    if isinstance(binding, dict):
        allowed = binding.get('writeFiles', [])
        if not isinstance(allowed, list) or not all(isinstance(p, str) for p in allowed):
            report('error', 'invalid-write-files', '执行配置中的 writeFiles 格式错误。', roleId=rid)
        elif set(allowed) - set(team.module_files(member)):
            report('error', 'outside-modules', '执行配置授权了模块写集之外的文件。', roleId=rid)

    links = navigation(root, nav) if 'navigation' in row else {}
    for module in row['modules']:
        mid = module['moduleId']
        owner = dict(roleId=row['roleId'], moduleId=mid)
        for path in module['writeSet']:
            if not any(path == s or s.endswith('/') and path.startswith(s) for s in scopes):
                report('error', 'outside-boundary', '模块写集超出角色边界第 1 节。', path=path, **owner)
        for feature in module['features']:
            audit_core_files(root, row, module, feature, report)
            fid = feature['featureId']
            item = links.get((mid, fid))
            default = posixpath.join(folder, 'docs/feature', mid, fid+'.md')
            target = item[1] if item else default
            if item and item[0] != feature['featureName']:
                report('warning', 'feature-name', '导航与清单中的功能名称不同。', featureId=fid, path=nav, **owner)
            try:
                if local_path(root, target).is_file():
                    feature['entry'] = target
                elif item or 'navigation' in row:
                    report('warning', 'missing-entry', '未找到功能入口或说明。', featureId=fid, path=target, **owner)
            except LOCATION_ERRORS:
                report('error', 'unsafe-entry', '功能入口指向不允许的路径。', featureId=fid, path=nav, **owner)
    return row, scopes


def build_map(root, extra, *, exclude_workspace=False):
    issues = []

    def report(severity, code, message, **details):
        issues.append(dict(severity=severity, code=code, message=message, **details))

    def invalid(location, exc):
        reason = str(exc) if isinstance(exc, Rejected) else '无法读取角色登记或角色文件。'
        report('error', 'invalid-card', reason, path=location)

    try:
        config = team.project_config(root)
    except LOCATION_ERRORS:
        report('error', 'invalid-configuration', '无法解析项目配置，继续检查标准目录。', path='.ans/project.json')
        config = {}
    try:
        team.check_identities(config)
    except Rejected as exc:
        report('error', 'invalid-configuration', str(exc), path='.ans/project.json')
        if not isinstance(config.get('schedulerRoleId'), str) or not config['schedulerRoleId'].strip():
            config.pop('schedulerRoleId', None)
    entries = []
    for card, role in team.discover_cards(root, config, invalid):
        try:
            if team.archived(root, card):
                report('error', 'archived-binding', '项目配置仍引用已归档的角色。', path=card)
                continue
            entries.append(member_row(root, role, config, report))
        except LOCATION_ERRORS as exc:
            invalid(card, exc)
    if not entries:
        report('warning', 'empty-roster', '没有找到在岗组员，请核对项目目录或建立角色卡。')

    members = [row for row, _ in entries]
    files = {}

    def record(path):
        key = team.file_key(path)
        if key not in files:
            files[key] = dict(path=path, exists=safe(root, path).is_file(), owners=[], features=[])
        return files[key]

    for row in members:
        for module in row['modules']:
            for path in module['writeSet']:
                record(path)['owners'].append(dict(roleId=row['roleId'], moduleId=module['moduleId']))
    modules = [m for row in members for m in row['modules']]
    declared = len(files)
    # Index references separately, after ownership. A dependency may be outside
    # the scanned roots and must never add a module owner or expand a write set.
    covered = 0
    for row in members:
        for module in row['modules']:
            for feature in module['features']:
                if feature.get('coreFiles') and not feature.get('coreFilesInvalid'):
                    covered += 1
                location = feature_location(row, module, feature)
                for item in feature.get('coreFiles', []):
                    metadata = {k: v for k, v in item.items() if k != 'path'}
                    record(item['path'])['features'].append(location | metadata)
    for conflict in conflicts(entries):
        if 'flowId' in conflict:
            report('error', 'duplicate-flow', '流程标识重复。', flowId=conflict['flowId'], owners=conflict['owners'])
            continue
        path = conflict.get('path')
        if path and len(files.get(team.file_key(path), {}).get('owners', [])) > 1:
            continue  # Report the complete list of module owners below.
        report('error', 'scope-conflict' if path else 'duplicate-role', conflict['reason'],
               **{k: v for k, v in conflict.items() if k != 'reason'})

    roots = set()
    configured = config.get('sourceRoots', [])
    if not isinstance(configured, list):
        report('error', 'invalid-root', 'sourceRoots 应为项目相对目录列表。')
        configured = []
    for name in [*DEFAULT_ROOTS, *configured, *extra]:
        try:
            team.require(isinstance(name, str), 'Invalid root')
            name = name.rstrip('/')
            folder = local_path(root, name)
            team.require(not any(p.startswith('.') for p in name.split('/')), 'Private root')
            if folder.is_dir():
                roots.add(name)
            elif name not in DEFAULT_ROOTS:
                report('warning', 'missing-root', '扫描目录不存在。', path=name)
        except LOCATION_ERRORS:
            report('error', 'invalid-root', '不能扫描越界、链接或私有目录。')
    sources = [r for r in sorted(roots) if not any(r.startswith(p+'/') for p in roots)]
    for path in source_files(root, sources, report):
        if path != OUTPUT and not (exclude_workspace and team.file_key(path).startswith('docs/workspace/')):
            record(path)['scanned'] = True
    indexed = sorted(files.values(), key=lambda obj: team.file_key(obj['path']))
    unowned = missing = 0
    for file in indexed:
        path = file['path']
        owners = file['owners']
        related = {}
        for ref in file['features']:
            key = (ref['roleId'], ref['moduleId'], ref['featureId'])
            related[key] = {k: ref[k] for k in ('roleId', 'moduleId', 'featureId', 'flowId') if k in ref}
        links = dict(features=list(related.values())) if related else {}
        if not owners:
            unowned += 1
            message = '只读依赖尚未登记到任何模块写集。' if related else '扫描范围内的文件尚未登记到模块。'
            report('warning', 'unowned-file', message, path=path, **links)
        elif len(owners) > 1:
            report('error', 'duplicate-owner', '同一文件由多个模块认领。', path=path, owners=owners, **links)
        if not file['exists']:
            missing += 1
            message = '写集文件尚未创建或路径已失效。' if owners else '只读依赖文件尚未创建或路径已失效。'
            report('warning', 'missing-file', message, path=path, owners=owners, **links)
    errors = sum(i['severity'] == 'error' for i in issues)
    issues.sort(key=lambda i: (i['severity'], i['code'], i.get('path', '')))
    return dict(schemaVersion=1, status='audit-failed' if errors else 'ok', project=root.name,
                leader=dict(roleId=config.get('schedulerRoleId', 'leader'), roleName='组长'),
                summary=dict(members=len(members), modules=len(modules),
                             features=sum(len(m['features']) for m in modules), files=declared,
                             coreFiles=sum(bool(f['features']) for f in indexed),
                             coreRefs=sum(len(f['features']) for f in indexed), coveredFeatures=covered,
                             unowned=unowned, missing=missing, errors=errors, warnings=len(issues)-errors),
                sourceRoots=sources, members=members, files=indexed, issues=issues)


def project_map(root, request):
    team.require(set(request) <= {'check', 'sourceRoots'} and type(request.get('check', False)) is bool
                 and isinstance(request.get('sourceRoots', []), list), 'Expected check and/or sourceRoots')
    result = build_map(root, request.get('sourceRoots', []))
    if request.get('check'):
        return result
    target = safe(root, OUTPUT)
    team.require(not any(team.file_key(row['path']) == OUTPUT and row['owners'] for row in result['files']),
                 'Refusing to replace a module file')
    if target.exists():
        team.require(target.is_file() and target.stat().st_nlink == 1 and
                     target.read_text(encoding='utf-8').startswith(MARKER+'\n'),
                     'Refusing to overwrite a non-generated project map')
    page = render_map(result).encode('utf-8')
    if not target.exists() or target.read_bytes() != page:
        atomic(target, page)
    return {k: result[k] for k in ('status', 'summary', 'sourceRoots')} | {'map': OUTPUT}


def render_map(result, *, workspace=False):
    template = TEMPLATE.read_text(encoding='utf-8')
    team.require(template.startswith(MARKER+'\n') and template.count('__MAP_JSON__') == 1, 'Invalid project map template')
    if workspace:
        # A srcdoc frame resolves links relative to docs/workspace/index.html.
        template = template.replace('<head>', '<head><base href="../">', 1)
    data = json.dumps(result, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    return template.replace('__MAP_JSON__', data)


def open_project_map(root, request):
    """Refresh the fixed report first, even when the audit finds problems."""
    team.require(set(request) <= {'sourceRoots'}, 'open-project-map only accepts sourceRoots')
    result = project_map(root, request)
    return launch_page(root, OUTPUT, result, '地图')


def launch_page(root, output, result, title, *, fragment=''):
    url = safe(root, output).as_uri()
    if fragment:
        url += '#'+fragment
    try:
        opened = bool(webbrowser.open_new_tab(url))
    except (webbrowser.Error, OSError):
        opened = False
    result.update(url=url, opened=opened)
    if not opened:
        result['message'] = title+'已生成，无法启动默认浏览器。请在本地浏览器中打开返回的 url。'
        if result['status'] == 'ok':
            result['status'] = 'open-failed'
    return result
