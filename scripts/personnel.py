"""Leader-only staffing changes. All writes go through fixed project paths."""
from copy import deepcopy
import json
from pathlib import Path
import re

from coordination_store import MARKER, Rejected, Store, atomic, file_hash, looks_like_task_page, now, read_task_page, safe
from team import (ARCHIVE, DOCS, FLOW_FIELDS, GOVERNANCE, ROLE_DIRS, archived, boundary_paths, card_identity, documents,
                  file_key, flow_conflicts, flow_note, identifier, leaders, module_files, project_config, recruit,
                  require, reserved, roster, sync_core_tables, validate_member)

CONFIG = '.ans/project.json'
FIXED_ROOTS = {'src', 'scripts', 'test', 'tests', 'common', 'source', 'node_modules'}
EVIDENCE = {'acceptance', 'evidence', 'reports', 'validation', '验收', '测试报告', '证据'}
BASIC = {'README.md', '.gitignore'}
SETTINGS = {'maxConcurrentWorkers', 'sourceRoots', 'designFiles'}


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2)+'\n'


def canonical(root, name):
    path = safe(root, name)
    require(path.relative_to(root).as_posix() == name and all(
        part.isprintable() and not part.endswith((' ', '.')) and not reserved(part)
        and not set('*?[]<>|"') & set(part) for part in Path(name).parts),
        'Invalid leader path: '+name)
    require(not path.exists() or path.is_file() and path.stat().st_nlink == 1,
            'Expected ordinary unlinked file: '+name)
    return path


def source_roots(config):
    roots = config.get('sourceRoots', [])
    require(isinstance(roots, list) and all(isinstance(r, str) and r.strip('/') for r in roots),
            'Invalid sourceRoots')
    return {file_key(r.rstrip('/')) for r in roots}


def managed_path(root, name, config):
    """Source exclusions cannot be relaxed by project configuration."""
    path = canonical(root, name)
    parts = name.split('/')
    key = file_key(name)
    if name == CONFIG:
        return path
    directories = key.split('/')[:-1]
    if parts[0] in ROLE_DIRS and len(parts) >= 3:
        # A member identifier such as "test" is not a program directory.
        directories = directories[2:]
    require(not any(part in FIXED_ROOTS or part.startswith('.') for part in directories)
            and not any(key == r or key.startswith(r+'/') for r in source_roots(config)),
            'Source or private path is read-only: '+name)
    if name in BASIC:
        return path
    require(parts[0] == 'docs' or parts[0] in ROLE_DIRS and len(parts) >= 3,
            'Outside leader scope: '+name)
    structured = parts[0] in ROLE_DIRS and len(parts) == 3 and parts[-1] in GOVERNANCE
    require(structured or path.suffix.lower() in {'.md', '.txt', '.rst', '.adoc'},
            'Not a project document: '+name)
    return path


def write_batch(root, changes, config):
    """Preflight every target, atomically replace files and undo partial failures."""
    targets = {name: managed_path(root, name, config) for name in changes}
    before = {n: p.read_bytes() if p.exists() else None for n, p in targets.items()}
    written = []
    try:
        for name, value in changes.items():
            data = value.encode('utf-8')
            if before[name] != data:
                atomic(targets[name], data)
                written.append(name)
    except OSError:
        for name in reversed(written):
            if before[name] is None:
                targets[name].unlink(missing_ok=True)
            else:
                atomic(targets[name], before[name])
        raise
    return written


def task_records(root, *, verified_only=False):
    folder = safe(root, 'docs/scheduling')
    if not folder.is_dir():
        return
    for p in folder.iterdir():
        path = safe(root, p.relative_to(root).as_posix())
        if path.is_file() and p.suffix == '.md' and looks_like_task_page(path):
            yield read_task_page(path, p.stem)[0]
        elif not verified_only and path.is_dir() and (path/'state.json').is_file():
            yield Store(root, p.name).load()


def reservations(root):
    for record in task_records(root):
        state, plan = record['state'], record['plan']
        active = {n['nodeId'] for n in state['nodes'] if n.get('active')}
        for node in plan['nodes']:
            if node['nodeId'] in active:
                yield plan['taskId'], node, state.get('acceptanceAuthority', {}).get('roleId'), plan


def overlaps(first, second):
    a, b = file_key(first), file_key(second)
    return a == b or a.endswith('/') and b.startswith(a) or b.endswith('/') and a.startswith(b)


def conflicts(entries):
    yield from flow_conflicts(row for row, _ in entries)
    claims = {}
    ids = set()
    for row, scopes in entries:
        rid = row['roleId']
        if rid.casefold() in ids:
            yield {'reason': 'Duplicate roleId', 'roleId': rid}
        ids.add(rid.casefold())
        folder = Path(row['card']).parent
        paths = scopes | {row['card'], row['boundary'], Path(row['boundary']).with_suffix('.yaml').as_posix()}
        paths |= {(folder/f).as_posix() for f in GOVERNANCE}
        for path in sorted(paths):
            for old, owner in claims.items():
                if owner != rid and overlaps(old, path):
                    yield {'reason': 'File already owned by '+owner, 'path': path, 'roleId': rid}
            claims[path] = rid


def check_conflicts(root, data):
    require(set(data) <= {'member'}, 'Expected optional member')
    entries = list(roster(root))
    issues = []
    if 'member' in data:
        candidate = data['member']
        validate_member(root, candidate)
        rid = candidate['roleId']
        card = next((r['card'] for r, _ in entries if r['roleId'] == rid), '角色卡/'+rid+'/role-card.md')
        entries = [(r, s) for r, s in entries if r['roleId'] != rid]
        entries.append(({**candidate, 'card': card, 'boundary': Path(card).with_name('boundary.md').as_posix()},
                        set(module_files(candidate))))
    issues.extend(conflicts(entries))
    running = {}
    for task, node, judge, _ in reservations(root):
        if 'member' in data and rid in {node['roleId'], judge}:
            issues.append({'reason': 'Active role', 'taskId': task, 'roleId': rid})
        for path in node['writeSet']:
            if file_key(path) in running or 'member' in data and any(overlaps(path, p) for p in module_files(candidate)):
                issues.append({'reason': 'Active write', 'path': path, 'taskId': task})
            running[file_key(path)] = task
    return {'status': 'ok' if not issues else 'conflict', 'conflicts': issues}


def ensure_idle(root, roles, paths, config_changed=False):
    files = {file_key(p) for p in paths}
    for task, node, judge, plan in reservations(root):
        busy = roles.intersection({judge, node['roleId']})
        busy = busy or files.intersection(file_key(s) for s in node['writeSet']+node.get('readSet', []))
        busy = busy or config_changed and plan.get('configPath', CONFIG) == CONFIG
        require(not busy, 'Active assignment in '+task+' must stop before changing ownership or inputs')


def update_settings(root, config, data):
    require(set(data) == {'settings'} and isinstance(data['settings'], dict), 'Expected settings')
    settings = data['settings']
    require(settings and set(settings) <= SETTINGS, 'Only basic project settings can be changed')
    if 'maxConcurrentWorkers' in settings:
        cap = settings['maxConcurrentWorkers']
        require(type(cap) == int and cap > 0, 'Invalid worker capacity')
    if 'sourceRoots' in settings:
        roots = source_roots(settings)
        require(source_roots(config) <= roots, 'Leader cannot remove source protection')
        for name in roots:
            path = safe(root, name)
            require(path.relative_to(root).as_posix() == name and not path.is_file()
                    and name.split('/')[0] not in {*ROLE_DIRS, 'docs', '.ans', '.git'},
                    'Expected a project source directory')
    if 'designFiles' in settings:
        paths = settings['designFiles']
        require(isinstance(paths, list) and paths and all(
            isinstance(p, str) and p.startswith('docs/') and p.endswith('.md')
            and not p.startswith('docs/scheduling/') for p in paths), 'Expected design documents in docs/')
        for name in paths:
            managed_path(root, name, config)
    updated = {'schemaVersion': 1, 'roles': {}, 'schedulerRoleId': 'leader'} if not config else dict(config)
    updated.update(settings)
    ensure_idle(root, set(), [CONFIG], True)
    return {CONFIG: dump(updated)}


def write_document(root, config, data):
    require(set(data) == {'path', 'content'} and isinstance(data['content'], str), 'Expected path and content')
    name, content = data['path'], data['content']
    path = managed_path(root, name, config)
    if name == CONFIG:
        proposed = json.loads(content)
        require(isinstance(proposed, dict), 'Expected configuration object')
        current = config or {'schemaVersion': 1, 'roles': {}, 'schedulerRoleId': 'leader'}
        require({k: v for k, v in proposed.items() if k not in SETTINGS} ==
                {k: v for k, v in current.items() if k not in SETTINGS},
                'Use update-config for basic settings only')
        return update_settings(root, config, {'settings': {k: v for k, v in proposed.items()
                                                           if k in SETTINGS and current.get(k) != v}})
    parts = name.split('/')
    key = file_key(name)
    subdirs = key.split('/')[2:-1] if parts[0] in ROLE_DIRS else key.split('/')[1:-1]
    require(not set(subdirs) & EVIDENCE
            and (not key.startswith('docs/scheduling/') or key.startswith('docs/scheduling/plans/'))
            and MARKER.strip() not in content.encode()
            and '\x00' not in content, 'Protected task record or evidence')
    if parts[0] in ROLE_DIRS:
        require(len(parts) >= 3 and not archived(root, '/'.join(parts[:2])+'/role-card.md'),
                'Archived role is read-only')
        require(safe(root, '/'.join(parts[:2])+'/role-card.md').is_file(), 'Unknown member directory')
        if len(parts) == 3 and parts[-1] == 'role-card.md':
            require(path.is_file(), 'Use create-member for new roles')
            current = path.read_text(encoding='utf-8-sig')
            head, marker, _ = current.partition('<!-- ANS-CARD-END -->')
            require(content.startswith((head+marker).rstrip()+'\n'), 'Use update-member for role definition changes')
            ensure_idle(root, {card_identity(path)['roleId']}, [name])
        else:
            require(path.name.casefold() not in GOVERNANCE and path.name.casefold() != 'feature-map.md'
                    and not re.match(r'^[a-f0-9]{16}-(role-card|feature-map)\.md$', path.name),
                    'Use structured staffing commands for role definitions, navigation and boundaries')
    criteria = config.get('acceptanceAuthority', {}).get('criteriaFiles', [])
    require(key not in {file_key(p) for p in criteria} and not (
        path.exists() and (re.match(r'\d{4}-\d\d-\d\d', path.name)
                           or MARKER.strip() in path.read_bytes())), 'Protected evidence or historical record')
    ensure_idle(root, set(), [name])
    return {name: content}


def pick(items, key, value):
    selected = next((item for item in items if item[key] == value), None)
    require(selected is not None, 'Unknown '+key+': '+str(value))
    return selected


def member_data(row):
    return deepcopy({k: v for k, v in row.items() if k in ('roleId', 'roleName', 'group', 'description', 'modules')})


def change_member(command, data, member, recipient):
    def fields(*keys):
        require(set(data) == {'roleId', *keys}, 'Unexpected or missing fields for '+command)

    if command == 'update-member':
        patch = {k: v for k, v in data.items() if k != 'roleId'}
        require(patch and set(patch) <= {'roleName', 'group', 'description'}, 'Expected member metadata')
        member.update(patch)
        return
    if command == 'remove-member':
        fields()
        return
    if command == 'add-module':
        fields('module')
        member['modules'].append(data['module'])
        return
    mid = data.get('moduleId')
    module = pick(member['modules'], 'moduleId', mid)
    if command == 'update-module':
        patch = {k: v for k, v in data.items() if k not in {'roleId', 'moduleId'}}
        require(patch and set(patch) <= FLOW_FIELDS | {'moduleName', 'writeSet'}, 'Expected module metadata or writeSet')
        module.update(patch)
    elif command == 'transfer-module':
        fields('moduleId', 'toRoleId')
        member['modules'].remove(module)
        recipient['modules'].append(module)
    elif command == 'remove-module':
        fields('moduleId')
        member['modules'].remove(module)
    elif command == 'add-feature':
        fields('moduleId', 'feature')
        module['features'].append(data['feature'])
    elif command == 'update-feature':
        patch = {k: v for k, v in data.items() if k not in {'roleId', 'moduleId', 'featureId'}}
        require(patch and set(patch) <= FLOW_FIELDS | {'featureName', 'coreFiles'}, 'Expected feature metadata')
        pick(module['features'], 'featureId', data.get('featureId')).update(patch)
    elif command == 'remove-feature':
        fields('moduleId', 'featureId')
        module['features'].remove(pick(module['features'], 'featureId', data['featureId']))
    else:
        raise Rejected('Unknown staffing operation')


def merge_boundary(root, row, new, generated):
    """Keep unrelated historical grants, notes and manual restrictions."""
    old = safe(root, row['boundary']).read_text(encoding='utf-8-sig')
    prefix, section, tail = old.partition('## Section 1')
    require(section and not prefix.strip().startswith('## '), 'Unsupported boundary layout')
    table = re.search(r'(?m)(?:^\|.*\n?)+', tail)
    require(table is not None, 'Missing boundary table')
    previous = set(module_files(row))
    current = set(module_files(new))
    base = Path(row['card']).parent.as_posix()
    grants = {}
    for line in table[0].splitlines()[2:]:
        cols = line.strip('|').split('|')
        require(len(cols) == 3 and cols[1].strip().startswith('`') and cols[1].strip().endswith('`'),
                'Unsupported boundary row')
        kind, path, purpose = (col.strip() for col in cols)
        path = path.strip('`')
        if path not in previous-current or path in {base+'/'+n for n in DOCS}:
            grants[path] = (kind, purpose)
    for module in new['modules']:
        for name in module['writeSet']:
            if name not in grants and not any(d.endswith('/') and name.startswith(d) for d in grants):
                grants[name] = ('单文件', module['moduleName'])
            elif name in previous and name in grants:
                for before in row['modules']:
                    if grants[name][1] == before['moduleName'] and name in before['writeSet']:
                        grants[name] = ('单文件', module['moduleName'])
    lines = '\n'.join('| '+kind+' | `'+path+'` | '+purpose+' |' for path, (kind, purpose) in grants.items())
    header = '\n'.join(table[0].splitlines()[:2])
    rest = tail[table.end():]
    prefix = prefix.replace('# '+row['roleName']+'边界', '# '+new['roleName']+'边界', 1)
    generated['boundary.md'] = prefix+section+tail[:table.start()]+header+'\n'+lines+'\n'+rest
    # Emit YAML with JSON-quoted scalars, preserving the Markdown row order.
    quote = lambda v: json.dumps(v, ensure_ascii=False)
    mirror = 'source: boundary.md\nsection1:\n  entries:\n'
    for name, (kind, purpose) in grants.items():
        mirror += f'    - type: {quote(kind)}\n      path: {quote(name)}\n      purpose: {quote(purpose)}\n'
    notes = [line for line in rest.splitlines() if line.strip()]
    if notes:
        mirror += '  notes:\n'+''.join('    - '+quote(n)+'\n' for n in notes)
    generated['boundary.yaml'] = mirror
    return set(grants)


def edit_rows(text, pattern, previous, current, render):
    """Patch identified rows in place, leaving free-form paragraphs between them intact."""
    lines = text.splitlines()
    rows = {}
    for i, line in enumerate(lines):
        match = re.match(pattern, line)
        if match and match[1] in previous:
            if match[1] in rows:
                return None
            rows[match[1]] = i
    if not rows or set(rows) != set(previous):
        return None  # Unknown layouts require the full migration snapshot.
    last = max(rows.values())
    table = lines[last].startswith('|')
    for key, i in rows.items():
        lines[i] = render(key, lines[i], table) if key in current else None
    lines[last+1:last+1] = [render(key, None, table) for key in current if key not in rows]
    return '\n'.join(line for line in lines if line is not None).rstrip('\n')+'\n\n'


def feature_table(intro, mid, features, previous):
    """Match both generated lists and migrated tables by stable feature ID."""
    old_notes = {f['featureId']: flow_note(f) for f in previous}
    current = {f['featureId']: f for f in features}

    def render(fid, line, table):
        feature = current[fid]
        name = feature['featureName']
        note = flow_note(feature)
        if line is None:
            link = f'[{name}](docs/feature/{mid}/{fid}.md)'
            if table:
                return f'| {link} `{fid}` | {note or "见功能说明。"} |'
            return f'- {link} (`{fid}`)'+(' · '+note if note else '')
        line = line[0]+' ['+name+line[line.index(']('):]
        old_note = old_notes[fid]
        if note and note != old_note:
            if old_note and old_note in line:
                line = line.replace(old_note, note, 1)
            elif line.startswith('|'):
                line = line.rstrip(' |')+' · '+note+' |'
            else:
                line += ' · '+note
        return line

    return edit_rows(intro, r'^(?:\||-) \[.*?\]\(.*?\) \(?`([\w-]+)`(?:\)| \|)', old_notes, current, render)


def navigation(existing, generated, old, new):
    """Reuse hand-written descriptions and links for unchanged module sections."""
    split = r'(?=<a id="[\w-]+"></a>)'
    if '<a id="' not in existing:
        return None
    history = '## 历史参考'
    ending = '<!-- ANS-NAV-END -->'
    saved, separator, tail = existing.partition(ending if ending in existing else history)
    if separator == history:
        tail = '\n\n'+history+tail
    head, *sections = re.split(split, saved)
    if '<!-- ANS-NAV -->' not in head:
        head = head.rstrip()+'\n\n<!-- ANS-NAV -->\n\n'
    head = head.replace('# '+old['roleName']+'功能导航', '# '+new['roleName']+'功能导航', 1)
    original = {s.split('"')[1]: s for s in sections}
    previous = {m['moduleId']: m for m in old['modules']}
    template = re.split(split, generated.partition(ending)[0])[1:]
    result = [head.rstrip()]
    for module, generated_section in zip(new['modules'], template):
        text = generated_section
        mid = module['moduleId']
        before = previous.get(mid)
        if before and mid in original:
            if before['features'] == module['features'] and before['writeSet'] == module['writeSet']:
                text = original[mid].replace('## '+before['moduleName'], '## '+module['moduleName'], 1)
            else:
                intro, marker, writes = original[mid].partition('**模块文件写集**')
                if before['features'] != module['features']:
                    intro = feature_table(intro, mid, module['features'], before['features'])
                if before['writeSet'] != module['writeSet']:
                    writes = edit_rows(writes, r'^- \[?`([^`]+)`', before['writeSet'], module['writeSet'],
                                       lambda path, line, table: line or f'- `{path}`')
                if not marker or not intro or not writes:
                    return None
                text = intro.replace('## '+before['moduleName'], '## '+module['moduleName'], 1)
                text += marker+writes
            old_note, note = flow_note(before), flow_note(module)
            if note and old_note != note and note not in text:
                if old_note and old_note in text:
                    text = text.replace(old_note, note, 1)
                else:
                    text = re.sub(r'(?m)^## .+$', lambda m: m[0]+'\n\n'+note, text, count=1)
        result.append(text.strip())
    return '\n\n'.join(result)+'\n\n'+ending+(tail or '\n')


def render_change(root, row, new, command, data):
    folder = Path(row['card']).parent.as_posix()
    generated, required = documents(new, folder)
    for name in module_files(new):
        if name.split('/')[0].casefold() in ROLE_DIRS:
            require(name in required or name.startswith(folder+'/docs/') and name.endswith('.md'),
                    'Invalid member work document: '+name)
    updates = {}
    old = member_data(row)
    old_docs, _ = documents(old, folder)
    nav_path = safe(root, folder+'/feature-map.md')
    table_only = command == 'update-feature' and set(data) == {'roleId', 'moduleId', 'featureId', 'coreFiles'}
    merged = None
    if nav_path.is_file():
        existing = nav_path.read_text(encoding='utf-8-sig')
        merged = existing if table_only else navigation(existing, generated['feature-map.md'], old, new)
        if merged:
            generated['feature-map.md'] = sync_core_tables(merged, new, folder)
    scopes = boundary_paths(root, row['boundary']) if table_only else merge_boundary(root, row, new, generated)
    for filename, text in generated.items():
        if table_only and filename not in {'member.json', 'feature-map.md', 'changelog.md'}:
            continue
        path = folder+'/'+filename
        dest = safe(root, path)
        if filename.startswith('docs/feature/') and filename in old_docs and not dest.exists():
            if ']('+filename+')' not in generated['feature-map.md']:
                continue
        if dest.exists():
            if filename in {'boundary.md', 'boundary.yaml', 'member.json'}:
                if filename.startswith('boundary.') and old['modules'] == new['modules'] and old['roleName'] == new['roleName']:
                    continue
            elif filename == 'feature-map.md' and merged:
                updates[path] = text
                continue
            elif filename in {'feature-map.md', 'role-card.md', 'functional-description.md'}:
                existing = dest.read_text(encoding='utf-8-sig')
                if existing != old_docs.get(filename):
                    if filename == 'functional-description.md':
                        continue
                    if filename == 'role-card.md' and '<!-- ANS-CARD-END -->' in existing:
                        text = text.rstrip()+existing.partition('<!-- ANS-CARD-END -->')[2]
                    else:
                        # Handwritten cards may contain detailed workflows and reference links.
                        if filename == 'role-card.md' and '## 工作范围' in existing:
                            text += '\n## 工作范围'+existing.partition('## 工作范围')[2]
                        elif filename == 'role-card.md' and '## 工作立场' in existing:
                            text += '\n## 工作立场'+existing.partition('## 工作立场')[2]
                        if filename == 'feature-map.md' and '## 历史参考' in existing:
                            text += '\n## 历史参考'+existing.partition('## 历史参考')[2]
                            # An unanchored legacy index may have appended tables after its history.
                            text = sync_core_tables(text, new, folder)
                        snapshot = file_hash(root, path)[:16]+'-'+filename
                        updates[folder+'/'+snapshot] = existing
                        text += '\n[迁移前的完整说明]('+snapshot+')\n'
            elif filename == 'changelog.md':
                text = dest.read_text(encoding='utf-8-sig')
            elif filename.startswith('docs/feature/') and dest.read_text(encoding='utf-8-sig') == old_docs.get(filename):
                updates[path] = text
                continue
            else:
                continue  # A member's notes, feature work and API text are never reset.
        if filename == 'changelog.md':
            ref = ' / '.join(str(data[k]) for k in ('moduleId', 'featureId', 'toRoleId') if k in data)
            text = text.rstrip()+'\n\n- '+(now()+' '+command+' `'+data['roleId']+'` '+ref).rstrip()+'\n'
        updates[path] = text
    return updates, scopes


def sync_registry(config, row, new):
    """Retain approved subsets, never give new executable files to a member."""
    rid = row['roleId']
    for name in ('roleDefinitions', 'roles'):
        registry = config.get(name, {})
        if rid not in registry:
            continue
        entry = registry[rid]
        require(entry['card'] == row['card'], 'Inconsistent role registration')
        if new is None:
            del registry[rid]
        else:
            if 'roleName' in entry:
                entry['roleName'] = new['roleName']
            if 'writeFiles' in entry:
                files = set(module_files(new))
                entry['writeFiles'] = [p for p in entry['writeFiles'] if p in files]


def staff(root, config, command, data):
    entries = list(roster(root))
    rid = identifier(data.get('roleId'), 'roleId')
    ids = [rid]
    if command == 'transfer-module':
        target = identifier(data.get('toRoleId'), 'toRoleId')
        require(target.casefold() != rid.casefold(), 'Transfer needs another member')
        ids.append(target)
    selected = {}
    for role_id in ids:
        matches = [row for row, _ in entries if row['roleId'] == role_id]
        require(len(matches) == 1, 'Unknown or ambiguous roleId: '+role_id)
        row = matches[0]
        base = Path(row['card']).parent
        require(len(base.parts) == 2 and base.parts[0] in ROLE_DIRS and Path(row['card']).name == 'role-card.md'
                and row['boundary'] == (base/'boundary.md').as_posix(), 'Only standard role directories are writable')
        require(not row['legacy'], 'Migrate the legacy card before editing its modules')
        require(role_id.casefold() not in leaders(config), 'Leader cannot be a member')
        require(command != 'remove-member' or role_id != config.get('acceptanceAuthority', {}).get('roleId'),
                'Registered acceptance authority is pinned; unregister it through trusted review first')
        selected[role_id] = row
    changed = {i: member_data(r) for i, r in selected.items()}
    change_member(command, data, changed[rid], changed[ids[1]] if len(ids) == 2 else None)
    pending = {}
    if command == 'transfer-module':
        source = Path(selected[rid]['card']).parent
        destination = Path(selected[target]['card']).parent
        module = changed[target]['modules'][-1]
        relocated = {}
        for i, name in enumerate(module['writeSet']):
            if name.startswith(source.as_posix()+'/'):
                relative = Path(name).relative_to(source)
                require(relative.parts[0] == 'docs' and not set(relative.parts) & EVIDENCE,
                        'Keep role-wide work documents and independent evidence with their author')
                dest = (destination/relative).as_posix()
                require(not safe(root, dest).exists(), 'Destination work document already exists')
                module['writeSet'][i] = dest
                relocated[name] = dest
                if safe(root, name).is_file():
                    pending[dest] = safe(root, name).read_text(encoding='utf-8-sig')
        for feature in module['features']:
            for item in feature.get('coreFiles', []):
                if item['path'] in relocated:
                    item['path'] = relocated[item['path']]
    claims = [(r, s) for r, s in entries if r['roleId'] not in selected]
    registry = deepcopy(config)
    involved = set()
    for key, row in selected.items():
        involved.update(module_files(row))
        folder = Path(row['card']).parent.as_posix()
        if command == 'remove-member':
            pending[folder+'/'+ARCHIVE] = dump({'roleId': key, 'archivedAt': now()})
            log = folder+'/changelog.md'
            previous = safe(root, log)
            pending[log] = (previous.read_text(encoding='utf8') if previous.exists() else '')+'\n- '+now()+' remove-member\n'
            sync_registry(registry, row, None)
            continue
        new = changed[key]
        validate_member(root, new)
        require(new['roleName'].casefold() not in leaders(config), 'Leader name is reserved')
        involved.update(module_files(new))
        changes, scopes = render_change(root, row, new, command, data)
        pending.update({k: v for k, v in changes.items() if k not in pending})
        claims.append(({**row, **new}, scopes))
        sync_registry(registry, row, new)
    issue = next(conflicts(claims), None)
    if issue:
        raise Rejected(issue['reason']+': '+issue.get('path', issue['roleId']))
    if command == 'transfer-module':
        mid = data['moduleId']
        for feature in changed[target]['modules'][-1]['features']:
            rel = Path('docs/feature')/mid/(feature['featureId']+'.md')
            origin = safe(root, (source/rel).as_posix())
            dest = (destination/rel).as_posix()
            require(not safe(root, dest).exists(), 'Destination feature document already exists')
            if origin.is_file():
                pending[dest] = origin.read_text(encoding='utf-8-sig')
    if registry != config:
        pending[CONFIG] = dump(registry)
    ensure_idle(root, set(ids), involved | set(pending), registry != config)
    return pending


def manage(root, command, data):
    config = project_config(root)
    if command == 'create-member':
        require(set(data) == {'member'}, 'Expected member')
        member = data['member']
        validate_member(root, member)
        require(member['roleName'].casefold() not in leaders(config), 'Leader name is reserved')
        for module in member['modules']:
            require(module['moduleId'].casefold() not in FIXED_ROOTS,
                    'Source directory name cannot be a feature document directory')
        ensure_idle(root, {member['roleId']}, module_files(member))
        return recruit(root, member)
    if command == 'write-leader-file':
        changes = write_document(root, config, data)
    elif command == 'update-config':
        changes = update_settings(root, config, data)
    else:
        changes = staff(root, config, command, data)
    written = write_batch(root, changes, config)
    return {'status': 'archived' if command == 'remove-member' else 'updated', 'changedFiles': written,
            'configurationChanged': CONFIG in written}
