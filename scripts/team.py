"""Local team roster, member scaffolding and module ownership for task_ops."""
import json
import os
from pathlib import Path, PureWindowsPath
import posixpath
import re
import secrets
import tempfile
from urllib.parse import quote

from coordination_store import Rejected, Store, atomic, file_hash, safe, sha

COMMANDS = ('init-team', 'create-member', 'list-members', 'check-conflicts', 'project-map', 'open-project-map',
            'update-member', 'remove-member', 'add-module', 'update-module',
            'remove-module', 'transfer-module', 'add-feature', 'update-feature',
            'remove-feature', 'write-leader-file', 'update-config')
ROLE_DIRS = ('角色卡', 'role-cards')
DOCS = ('feature-map.md', 'memo.md', 'functional-description.md')
IDENTITY = ('roleName', 'moduleId', 'moduleName', 'featureId', 'featureName')
FLOW_FIELDS = {'description', 'flowId', 'flow'}
CORE_TYPES = {'entry': '入口', 'implementation': '实现', 'validation': '校验', 'test': '测试',
              'doc': '文档', 'config': '配置', 'dependency': '只读依赖'}
ARCHIVE = 'archived.json'
GOVERNANCE = {'role-card.md', 'boundary.md', 'boundary.yaml', 'member.json', 'changelog.md', ARCHIVE}


def require(condition, message):
    if not condition:
        raise Rejected(message)


def boundary_paths(root, path):
    """Read only backtick paths in the scope column of Markdown Section 1."""
    paths = set()
    active = False
    for line in safe(root, path).read_text(encoding='utf-8').splitlines():
        if line.lstrip().startswith('#'):
            is_section = 'section 1' in line.lower() or '第 1 节' in line or '第1节' in line
            if active and not is_section:
                break
            if is_section:
                active = True
        if active and line.lstrip().startswith('|'):
            columns = line.strip().split('|')
            if len(columns) >= 4:
                paths.update(re.findall(r'`([^`]+)`', columns[2]))
    return paths


def label(value, field):
    require(isinstance(value, str) and value.strip() == value and value
            and value.isprintable() and not set('|`<>') & set(value), 'Invalid '+field)
    return value


def identity(node):
    return {key: node[key] for key in IDENTITY if key in node}


def reserved(value):
    if hasattr(os.path, 'isreserved'):
        return os.path.isreserved(value)
    return PureWindowsPath(value).is_reserved()


def identifier(value, field):
    require(isinstance(value, str) and re.fullmatch(r'[\w-]+', value)
            and not reserved(value), 'Invalid '+field)
    return value


def file_key(path):
    return path.replace('\\', '/').casefold()


def project_config(root):
    path = safe(root, '.ans/project.json')
    config = json.loads(path.read_text(encoding='utf-8-sig')) if path.exists() else {}
    require(isinstance(config, dict), 'Invalid project configuration')
    return config


def leaders(config):
    return {'leader', '组长', label(config.get('schedulerRoleId', 'scheduler'), 'schedulerRoleId').casefold()}


def check_identities(config):
    reserved_ids = leaders(config)
    definitions = config.get('roleDefinitions', {})
    require(isinstance(definitions, dict) and isinstance(config.get('roles', {}), dict),
            'Invalid role registry')
    for rid, role in config.get('roles', {}).items():
        definition = definitions.get(rid, {})
        require(isinstance(rid, str) and rid.casefold() not in reserved_ids
                and isinstance(role, dict) and role.get('kind') != 'built-in'
                and isinstance(definition, dict) and definition.get('kind') != 'built-in',
                'Leader cannot be an executor: '+str(rid))
        require(str(role.get('roleName', definition.get('roleName', ''))).strip().casefold() not in reserved_ids,
                'Leader cannot be an executor: '+str(rid))
    authority = config.get('acceptanceAuthority')
    if isinstance(authority, dict):
        require(str(authority.get('roleId')).casefold() not in reserved_ids,
                'Leader cannot be acceptance authority')


def archived(root, card):
    return safe(root, Path(card).with_name(ARCHIVE).as_posix()).exists()


def exact_file(root, path):
    label(path, 'module file')
    target = safe(root, path)
    require(target.relative_to(root).as_posix() == path and not target.is_dir()
            and not set('*?[]"') & set(path)
            and not any(p.endswith((' ', '.')) or reserved(p)
                        for p in Path(path).parts), 'Expected exact module file: '+path)
    lower = path.casefold().split('/')
    require(not {'.git', '.ans'} & set(lower) and lower[:2] != ['docs', 'scheduling'],
            'Protected file: '+path)
    if lower[0] in ROLE_DIRS:
        require(lower[-1] not in GOVERNANCE, 'Protected file: '+path)


class CoreFileError(Rejected):
    """Stable per-row audit code, shared by staffing and the read-only project map."""
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def validate_core_file(root, module, item, seen):
    """A dependency is a reference only. It never contributes a file to the write set."""
    try:
        require(isinstance(item, dict) and {'path', 'purpose', 'type'} <= set(item)
                and set(item) <= {'path', 'purpose', 'type', 'symbol'}, 'Invalid coreFiles row')
        require(label(item['type'], 'core file type') in CORE_TYPES, 'Unknown core file type')
        label(item['purpose'], 'core file purpose')
        if 'symbol' in item:
            label(item['symbol'], 'core file symbol')
    except Rejected as exc:
        raise CoreFileError('invalid-core-file', str(exc)) from exc
    path = item['path']
    try:
        exact_file(root, path)
        parts = path.split('/')
        public = parts[2:] if parts[:2] == ['.github', 'workflows'] else parts
        require(public and not any(part.startswith('.') for part in public), 'Private path')
    except (OSError, ValueError) as exc:
        raise CoreFileError('unsafe-core-file', 'Expected a safe project-relative core file') from exc
    if item['type'] != 'dependency' and path not in module['writeSet']:
        raise CoreFileError('outside-core-write-set', 'Core file outside module writeSet: '+path)
    key = (file_key(path), item.get('symbol'))
    if key in seen:
        raise CoreFileError('duplicate-core-file', 'Duplicate core file and symbol: '+path)
    seen.add(key)


def validate_core_files(root, module, feature):
    if 'coreFiles' not in feature:
        return  # Legacy manifests can be completed one feature at a time.
    rows = feature['coreFiles']
    require(isinstance(rows, list) and rows, 'Expected nonempty coreFiles: '+feature['featureId'])
    seen = set()
    for item in rows:
        validate_core_file(root, module, item, seen)


def validate_flow(item):
    """Old cards can omit flow metadata. Descriptions always carry a flow ID."""
    if not FLOW_FIELDS.intersection(item):
        return
    identifier(item.get('flowId'), 'flowId')
    label(item.get('description'), 'description')
    if 'flow' in item:
        steps = item['flow']
        require(isinstance(steps, list) and len(steps) >= 2, 'Expected at least two flow steps')
        for step in steps:
            label(step, 'flow step')


def flow_conflicts(members):
    """Keep explicit flow IDs independent of names, order and module transfers."""
    index = {}
    for member in members:
        for module in member['modules']:
            for item in [module, *module['features']]:
                if 'flowId' not in item:
                    continue
                owner = dict(roleId=member['roleId'], moduleId=module['moduleId'])
                if 'featureId' in item:
                    owner['featureId'] = item['featureId']
                fid = item['flowId']
                index.setdefault(fid.casefold(), (fid, []))[1].append(owner)
    for fid, owners in index.values():
        if len(owners) > 1:
            yield dict(reason='Duplicate flowId: '+fid, flowId=fid, roleId=owners[0]['roleId'], owners=owners)


def flow_note(item):
    if 'flowId' not in item:
        return ''
    note = f"`{item['flowId']}` {item['description']}"
    if item.get('flow'):
        note += ' · '+' → '.join(item['flow'])
    return note


def validate_member(root, member):
    validate_member_structure(member)
    validate_module_files(root, member['modules'])


def validate_member_structure(member):
    require(isinstance(member, dict), 'member must be an object')
    require(set(member) <= {'roleId', 'roleName', 'description', 'group', 'modules'},
            'Unexpected member fields')
    identifier(member.get('roleId'), 'roleId')
    label(member.get('roleName'), 'roleName')
    for key in ('group', 'description'):
        if key in member:
            label(member[key], key)
    modules = member.get('modules')
    require(isinstance(modules, list) and modules, 'At least one module required')
    module_ids = set()
    for module in modules:
        require(isinstance(module, dict) and set(module) <= FLOW_FIELDS | {'moduleId', 'moduleName', 'writeSet', 'features'},
                'Invalid module fields')
        validate_flow(module)
        mid = identifier(module.get('moduleId'), 'moduleId').casefold()
        label(module.get('moduleName'), 'moduleName')
        require(mid not in module_ids, 'Duplicate moduleId: '+mid)
        module_ids.add(mid)
        features = module.get('features')
        require(isinstance(features, list) and features, 'Module needs features: '+mid)
        feature_ids = set()
        for feature in features:
            require(isinstance(feature, dict) and set(feature) <= FLOW_FIELDS | {'featureId', 'featureName', 'coreFiles'},
                    'Invalid feature fields')
            validate_flow(feature)
            fid = identifier(feature.get('featureId'), 'featureId').casefold()
            label(feature.get('featureName'), 'featureName')
            require(fid not in feature_ids, 'Duplicate featureId in '+mid+': '+fid)
            feature_ids.add(fid)


def validate_module_writes(root, modules):
    files = set()
    for module in modules:
        writes = module.get('writeSet')
        require(isinstance(writes, list) and writes, 'Nonempty module writeSet required: '+module['moduleId'])
        for path in writes:
            exact_file(root, path)
            key = file_key(path)
            require(key not in files, 'Duplicate file in member modules: '+path)
            files.add(key)


def validate_module_files(root, modules):
    validate_module_writes(root, modules)
    for module in modules:
        for feature in module['features']:
            validate_core_files(root, module, feature)


def module_files(member):
    return [path for module in member['modules'] for path in module['writeSet']]


def member_path(role):
    return Path(role['card']).with_name('member.json').as_posix()


def load_manifest_structure(root, role):
    """Validate structure only. The map checks write sets and core tables separately."""
    path = member_path(role)
    require('member' not in role or role['member'] == path, 'member must be beside the role card')
    source = safe(root, path)
    if not source.exists() and 'member' not in role:
        card = safe(root, role['card']).read_text(encoding='utf-8')
        require('<!-- ANS-MEMBER-V1 -->' not in card, 'Missing member.json: '+path)
        return None
    member = json.loads(source.read_text(encoding='utf-8'))
    validate_member_structure(member)
    return member


def load_manifest(root, role):
    member = load_manifest_structure(root, role)
    if member is not None:
        validate_module_files(root, member['modules'])
    return member


def read_member(root, role_id, role, scopes):
    """A sibling manifest narrows Section 1. Legacy card-only roles remain valid."""
    require(not archived(root, role['card']), 'Archived member: '+role_id)
    member = load_manifest(root, role)
    if member is None:
        return None
    require(member['roleId'] == role_id, 'Member roleId mismatch: '+role_id)
    require(role.get('roleName', member['roleName']) == member['roleName'], 'Member roleName mismatch')
    files = set(module_files(member))
    for item in files:
        require(any(scope == item or scope.endswith('/') and item.startswith(scope) for scope in scopes),
                'Module file outside boundary Section 1: '+item)
    require(set(role.get('writeFiles', [])) <= files, 'Configured file outside member modules')
    return member


def bind_node(root, node, role, member):
    if not member:
        require(not any(k in node for k in IDENTITY[1:]), 'Module selection requires member.json')
        title = card_identity(safe(root, role['card']))['roleName']
        node['roleName'] = label(role['roleName'], 'roleName') if 'roleName' in role else title
        return
    module = next((m for m in member['modules'] if m['moduleId'] == node.get('moduleId')), None)
    require(module is not None, 'Missing or unknown moduleId')
    feature = next((f for f in module['features'] if f['featureId'] == node.get('featureId')), None)
    require(feature is not None, 'Missing or unknown featureId for module')
    require(set(node['writeSet']) <= set(module['writeSet']), 'Node exceeds module writeSet')
    node.update(roleName=member['roleName'], moduleName=module['moduleName'],
                featureName=feature['featureName'])
    node['roleHashes']['member'] = file_hash(root, member_path(role))
    node['revisions']['member'] = node['roleHashes']['member']


def card_identity(card):
    text = card.read_text(encoding='utf-8-sig')
    title = next((s[2:].strip() for s in text.splitlines() if s.startswith('# ') and s[2:].strip()), card.parent.name)
    match = re.search(r'roleId[`)* ]*[:：][* ]*`?([\w-]+)', text)
    return {'roleId': match[1] if match else card.parent.name, 'roleName': title}


def discover_cards(root, config, on_error=None):
    # Prefer registered IDs, including projects with nonstandard folders. Never
    # return the execution configuration, credentials or check arguments.
    cards = {}
    def invalid(location, exc):
        if on_error is None:
            raise exc
        on_error(location, exc)

    if config:
        definitions = config.get('roleDefinitions', {})
        roles = config.get('roles', {})
        if not isinstance(roles, dict) or not isinstance(definitions, dict):
            invalid('.ans/project.json', Rejected('Invalid role registry'))
            definitions, roles = {}, {}
        registrations = [*definitions.items(), *roles.items()]
        judge = config.get('acceptanceAuthority')
        if isinstance(judge, dict):
            registrations.append((judge.get('roleId'), judge))
        for rid, entry in registrations:
            try:
                require(isinstance(entry, dict), 'Invalid role entry')
                if entry.get('kind') == 'built-in':
                    continue
                require(isinstance(rid, str) and rid, 'Invalid registered roleId')
                path = safe(root, entry['card']).relative_to(root).as_posix()
                previous = cards.get(path, {})
                require(previous.get('roleId', rid) == rid, 'More than one role registered for '+path)
                cards[path] = {**previous, 'roleId': rid, 'card': path, 'boundary': entry['boundary']}
                for key in ('roleName', 'member'):
                    if key in entry:
                        cards[path][key] = entry[key]
            except (KeyError, ValueError, OSError, TypeError) as exc:
                invalid('.ans/project.json', exc)
    for base in ROLE_DIRS:
        try:
            directory = safe(root, base)
            folders = sorted(directory.iterdir()) if directory.is_dir() else []
        except (OSError, ValueError) as exc:
            invalid(base, exc)
            continue
        for folder in folders:
            if not folder.is_dir() or folder.name.startswith('.'):
                continue
            prefix = folder.relative_to(root).as_posix()
            path = prefix+'/role-card.md'
            try:
                if archived(root, path):
                    continue
                if safe(root, path).is_file():
                    cards.setdefault(path, {'card': path, 'boundary': prefix+'/boundary.md'})
                elif on_error and safe(root, prefix+'/member.json').is_file():
                    invalid(path, Rejected('Missing role card'))
            except (OSError, ValueError) as exc:
                invalid(path, exc)
    return sorted(cards.items())


def roster(root):
    for path, role in discover_cards(root, project_config(root)):
        who = {**card_identity(safe(root, path)), **role}
        boundary = safe(root, role['boundary'])
        scopes = boundary_paths(root, role['boundary']) if boundary.is_file() else set()
        member = read_member(root, who['roleId'], role, scopes)
        yield {**(member or {**who, 'modules': []}), 'card': path,
               'boundary': role['boundary'], 'legacy': member is None}, scopes


def core_table(module, prefix):
    """Render navigation from the manifest. Keep ownership in the separate module write set."""
    def plain(value):
        return re.sub(r'([\\\[\]*_])', r'\\\1', value)

    rows = []
    for feature in module['features']:
        for item in feature.get('coreFiles', []):
            path = item['path']
            href = quote(posixpath.relpath(path, prefix))
            symbol = '`'+item['symbol']+'`' if 'symbol' in item else '—'
            rows.append(f"| {plain(feature['featureName'])} | [`{path}`]({href}) | {symbol} | "
                        f"{plain(item['purpose'])} | {CORE_TYPES[item['type']]} |")
    if not rows:
        return ''
    return '\n'.join(['<!-- ANS-CORE-FILES -->', '**功能点核心文件表**', '',
                      '| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |',
                      '| --- | --- | --- | --- | --- |', *rows, '<!-- ANS-CORE-FILES-END -->', '', ''])


def sync_core_tables(text, member, prefix):
    """Replace only marked blocks in either generated or migrated navigation."""
    tables = {m['moduleId']: core_table(m, prefix) for m in member['modules']}
    text = re.sub(r'(?ms)^<!-- ANS-CORE-FILES -->\n.*?^<!-- ANS-CORE-FILES-END -->\n?\n?', '', text)
    sections = re.split(r'(?m)(^<a id="[\w-]+"></a>$)', text)
    for i in range(1, len(sections), 2):
        mid = sections[i].split('"')[1]
        marker = re.search(r'(?m)^\*\*模块文件写集\*\*$', sections[i+1])
        if marker and mid in tables:
            at = marker.start()
            sections[i+1] = sections[i+1][:at]+tables.pop(mid)+sections[i+1][at:]
    # Older hand-written navigation may have no anchors. Append the missing tables
    # with their module IDs rather than replacing the author's links and notes.
    text = ''.join(sections)
    for mid, table in tables.items():
        if table:
            text = text.rstrip('\n')+'\n\n'+table.replace('**功能点核心文件表**',
                                                        f'**功能点核心文件表** `{mid}`', 1)
    return text


def documents(member, prefix):
    name = member['roleName']
    description = member.get('description', name)
    paths = [(p, m['moduleName']) for m in member['modules'] for p in m['writeSet']]
    required = [prefix+'/'+doc for doc in DOCS]
    declared = set(module_files(member))
    if prefix+'/api-spec.md' in declared:
        required.append(prefix+'/api-spec.md')
    paths += [(path, '组员工作文档') for path in required if path not in declared]
    card = (f"# {name}\n\n<!-- ANS-MEMBER-V1 -->\n\n{description}\n\n"
            f"角色 ID (roleId)：`{member['roleId']}`\n\n组别：{member.get('group', '项目组')}\n\n"
            "作为组员长期维护所分配的模块，接收组长派发的任务，核对功能、版本与文件范围，"
            "提交实际检查结果。跨模块变更交组长拆分。\n\n"
            "[模块与功能](feature-map.md) · [模块写集](member.json) · [角色边界](boundary.md) · "
            "[职责](functional-description.md) · [备忘录](memo.md)\n")
    boundary = f"# {name}边界\n\n## Section 1 可修改文件\n\n| 类型 | 可操作路径 | 用途 |\n| --- | --- | --- |\n"
    boundary += ''.join(f'| 单文件 | `{path}` | {purpose} |\n' for path, purpose in paths)
    # JSON strings are valid YAML scalars. No YAML library is needed at runtime.
    mirror = 'source: boundary.md\nsection1:\n  entries:\n'
    for path, purpose in paths:
        mirror += ('    - type: 单文件\n      path: '+json.dumps(path, ensure_ascii=False)
                   +'\n      purpose: '+json.dumps(purpose, ensure_ascii=False)+'\n')
    nav = [f'# {name}功能导航', '', '写集见 [member.json](member.json)。', '', '<!-- ANS-NAV -->']
    card += '\n## 模块与功能点\n\n| 模块 | 功能点 | 写集文件数 |\n| --- | --- | ---: |\n'
    result = {'boundary.md': boundary, 'boundary.yaml': mirror,
              'changelog.md': f'# {name}变更记录\n\n- create-member · `{member["roleId"]}`\n',
              'member.json': json.dumps(member, ensure_ascii=False, indent=2)+'\n',
              'memo.md': f'# {name}备忘录\n',
              'functional-description.md': f'# {name}职责\n\n{description}\n\n[模块和功能点](feature-map.md)\n'}
    if prefix+'/api-spec.md' in declared:
        result['api-spec.md'] = f'# {name}接口说明\n\n尚未核对实现与对外接口。\n'
    for module in member['modules']:
        mid = module['moduleId']
        titles = '、'.join(feature['featureName'] for feature in module['features'])
        card += f"| [{module['moduleName']}](feature-map.md#{mid}) `{mid}` | {titles} | {len(module['writeSet'])} |\n"
        nav.extend(['', f'<a id="{mid}"></a>', '', f"## {module['moduleName']} (`{mid}`)", ''])
        if flow_note(module):
            nav.extend([flow_note(module), ''])
        for feature in module['features']:
            fid, title = feature['featureId'], feature['featureName']
            doc = f'docs/feature/{mid}/{fid}.md'
            note = flow_note(feature)
            nav.append(f'- [{title}]({doc}) (`{fid}`)'+(' · '+note if note else ''))
            intro = note+'\n\n' if note else ''
            result[doc] = f"# {title}\n\n{name} / {module['moduleName']} / {title}\n\n{intro}计划中，尚未验证。\n"
            if prefix+'/'+doc not in module['writeSet']:
                require(prefix+'/'+doc not in declared, 'Feature document belongs to another module')
        nav.extend(['', '**模块文件写集**', ''])
        nav.extend(f'- `{path}`' for path in module['writeSet'])
    result['role-card.md'] = card+'\n<!-- ANS-CARD-END -->\n'
    result['feature-map.md'] = sync_core_tables('\n'.join(nav)+'\n\n<!-- ANS-NAV-END -->\n', member, prefix)
    return result, required


def recruit(root, member):
    validate_member(root, member)
    rid = member['roleId']
    require(rid.casefold() not in leaders(project_config(root)), 'Leader ID is reserved')
    base = 'role-cards' if (root/'role-cards').is_dir() and not (root/'角色卡').is_dir() else '角色卡'
    prefix = base+'/'+rid
    destination = safe(root, prefix)
    require(not destination.exists(), 'Member directory already exists')
    files = module_files(member)
    entries = list(roster(root))
    issue = next(flow_conflicts([member, *(other for other, _ in entries)]), None)
    if issue:
        raise Rejected(issue['reason'])
    for other, scopes in entries:
        protected = {other['card'], other['boundary'], member_path(other),
                     Path(other['boundary']).with_suffix('.yaml').as_posix(),
                     Path(other['card']).with_name('changelog.md').as_posix()}
        scopes = {file_key(path) for path in scopes | protected}
        require(other['roleId'].casefold() != rid.casefold(), 'Duplicate roleId')
        for path in files:
            require(not any(file_key(path) == s or s.endswith('/') and file_key(path).startswith(s)
                            for s in scopes),
                    'File already owned by '+other['roleId']+': '+path)
    artifacts, required = documents(member, prefix)
    for path in files:
        if path.split('/')[0].casefold() in ROLE_DIRS:
            require(path in required or path.startswith(prefix+'/docs/') and path.endswith('.md'),
                    'Invalid member work document: '+path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix='.recruit-') as staging:
        folder = Path(staging)/rid
        for sub in ('feature', 'design', 'change', 'fix'):
            (folder/'docs'/sub).mkdir(parents=True, exist_ok=True)
        for relative, content in artifacts.items():
            target = folder/relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding='utf-8', newline='\n')
        folder.rename(destination)
    refs = {'card': prefix+'/role-card.md', 'boundary': prefix+'/boundary.md',
            'member': prefix+'/member.json', 'roleName': member['roleName']}
    return {'status': 'created', 'roleId': rid, 'role': {**refs, 'writeFiles': files},
            'roleDefinition': {**refs, 'requiredWorkDocuments': required}}


def require_leader(root, token):
    auth = safe(root, '.ans/leader.json')
    require(auth.is_file(), 'Run init-team first')
    expected = json.loads(auth.read_text(encoding='utf-8'))['leaderHash']
    require(isinstance(token, str) and secrets.compare_digest(sha(token.encode()), expected),
            'Leader credential required')


def operate_team(root, command, request):
    root = Path(root).resolve()
    require(root.is_dir() and isinstance(request, dict), 'Project root and JSON object required')
    if command == 'list-members':
        require(not request, 'list-members takes no parameters')
        return {'status': 'ok', 'members': [row for row, _ in roster(root)]}
    if command in {'project-map', 'open-project-map'}:
        from project_map import open_project_map, project_map
        return open_project_map(root, request) if command == 'open-project-map' else project_map(root, request)
    from personnel import manage, check_conflicts
    if command == 'check-conflicts':
        return check_conflicts(root, request)
    with Store(root, '_team').locked():
        auth = safe(root, '.ans/leader.json')
        if command == 'init-team':
            require(not request and not auth.exists(), 'Expected empty request and uninitialized team')
            token = secrets.token_urlsafe(32)
            atomic(auth, json.dumps({'leaderHash': sha(token.encode())}).encode())
            return {'status': 'created', 'leaderToken': token}
        require_leader(root, request.get('leaderToken'))
        return manage(root, command, {k: v for k, v in request.items() if k != 'leaderToken'})
