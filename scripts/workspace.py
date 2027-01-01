"""Offline project workspace. The manifest owns only fixed outputs under docs/workspace."""
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlencode

from coordination_store import Store, atomic, safe, sha
from project_map import launch_page
import team
from team import require


EDITS = ('create-page', 'update-page', 'update-page-data', 'remove-page', 'update-menu')
COMMANDS = ('init-workspace', 'build-workspace', 'open-workspace', 'list-pages', 'open-page', *EDITS)
FOLDER = 'docs/workspace/'
INDEX = FOLDER+'index.html'
MANIFEST = 'menu.json'
ASSETS = Path(__file__).resolve().parents[1]/'assets/workspace'
GENERATOR = 'ANS workspace v1'
MARKER = '<!doctype html>\n<!-- '+GENERATOR+' -->\n'
BUILTINS = {
    'project-map': ('项目地图', '项目管理', 10), 'whiteboard': ('需求白板', '项目管理', 20),
    'members': ('团队成员', '团队协作', 30), 'tasks': ('任务看板', '团队协作', 40),
    'audit': ('审计报告', '质量检查', 50),
}
META = {'pageId', 'group', 'title', 'order', 'template', 'builtin'}
LOCATORS = ('pageId', 'taskId', 'planRevision', 'roleId', 'moduleId', 'featureId', 'flowId', 'path', 'nodeId')
SENSITIVE = re.compile(r'token|credential|password|passwd|secret|apikey|privatekey|authorization|cookie', re.I)


def json_text(obj):
    """One-pass escaping for an application/json element, including user-supplied HTML."""
    return (json.dumps(obj, ensure_ascii=False, allow_nan=False, separators=(',', ':'))
            .replace('&', r'\u0026').replace('<', r'\u003c').replace('>', r'\u003e')
            .replace('\u2028', r'\u2028').replace('\u2029', r'\u2029'))


def page_id(value):
    team.identifier(value, 'pageId')
    require(len(value) <= 64 and value.casefold() not in {'__proto__', 'prototype', 'constructor'},
            'Invalid pageId')
    return value


def public_data(value):
    if isinstance(value, dict):
        for name, child in value.items():
            require(isinstance(name, str) and not SENSITIVE.search(re.sub('[^a-z0-9]', '', name.casefold()))
                    and name not in {'__proto__', 'constructor', 'prototype'}, 'Private or unsafe page data field')
            public_data(child)
    elif isinstance(value, list):
        for child in value:
            public_data(child)


def validate_page(page):
    require(isinstance(page, dict), 'Expected page object')
    pid = page_id(page.get('pageId'))
    builtin = pid in BUILTINS
    require(page.get('builtin') is builtin and set(page) == (META if builtin else META | {'html', 'data'}),
            'Invalid page fields')
    for field in ('title', 'group'):
        text = page[field]
        require(isinstance(text, str) and text.strip() == text and text and text.isprintable(),
                'Expected nonempty '+field)
    require(type(page['order']) is int and abs(page['order']) < 2**53, 'Order must be a safe integer')
    if builtin:
        require(page['title'] == BUILTINS[pid][0] and page['template'] == 'builtin', 'Built-in page is read-only')
    else:
        require(page['template'] in ('data', 'architecture', 'html') and isinstance(page['html'], str),
                'Invalid custom page template or HTML')
        require(page['template'] != 'html' or page['html'].strip(), 'HTML template requires nonempty html')
        require(isinstance(page['data'], (dict, list)), 'Page data must be an object or array')
        public_data(page['data'])


def metadata(page):
    return {key: page[key] for key in ('pageId', 'title', 'group', 'order', 'template', 'builtin')}


def edit_pages(pages, command, request):
    if command == 'update-menu':
        items = request.get('items')
        require(set(request) == {'items'} and isinstance(items, list) and items, 'Expected menu items')
        seen = set()
        for item in items:
            require(isinstance(item, dict) and 'pageId' in item and 1 < len(item)
                    and set(item) <= {'pageId', 'group', 'order', 'title'}, 'Invalid menu item')
            pid = page_id(item['pageId'])
            require(pid in pages and pid not in seen, 'Unknown or duplicate menu item')
            require(pid not in BUILTINS or 'title' not in item, 'Built-in page titles are read-only')
            seen.add(pid)
            pages[pid].update(item)
            validate_page(pages[pid])
        return
    pid = page_id(request.get('pageId'))
    require(pid not in BUILTINS, 'Built-in page is read-only')
    require(set(request) <= {'pageId', 'title', 'group', 'order', 'template', 'data', 'html'},
            'Unknown custom page field')
    if command == 'create-page':
        require(pid.casefold() not in {p.casefold() for p in pages}, 'Page already exists')
        require('title' in request, 'Page title required')
        pages[pid] = dict(group='扩展', order=100, builtin=False, template='html' if 'html' in request else 'data',
                          data={}, html='')
    else:
        require(pid in pages, 'Unknown custom page')
    if command == 'remove-page':
        require(set(request) == {'pageId'}, 'Expected only pageId')
        del pages[pid]
        return
    require(len(request) > 1, 'No page changes specified')
    if command == 'update-page-data':
        require(set(request) == {'pageId', 'data'}, 'Expected pageId and data only')
    pages[pid].update(request)
    if 'html' in request and 'template' not in request:
        pages[pid]['template'] = 'html'
    validate_page(pages[pid])


def managed_names(pages):
    return {'index.html'} | {'pages/'+pid+'/'+name for pid in pages
                             for name in ('page.json', 'data.json', 'index.html')}


def checked_file(root, name):
    path = safe(root, FOLDER+name)
    if path.exists():
        require(path.is_file() and path.stat().st_nlink == 1, 'Expected a regular workspace file')
    else:
        require(all(not p.exists() or p.is_dir() for p in path.parents if p.is_relative_to(root)),
                'Workspace directory blocked by an ordinary file')
    return path


def read_workspace(root):
    """Verify ownership before using any saved state. Never take output paths from JSON."""
    target = checked_file(root, MANIFEST)
    if not target.exists():
        return {pid: dict(pageId=pid, title=t, group=g, order=n, builtin=True, template='builtin')
                for pid, (t, g, n) in BUILTINS.items()}, {}
    saved = target.read_bytes()
    manifest = json.loads(saved)
    require(isinstance(manifest, dict) and set(manifest) == {'generator', 'schemaVersion', 'menu', 'files'}
            and manifest.get('generator') == GENERATOR and manifest.get('schemaVersion') == 1
            and isinstance(manifest['menu'], list) and isinstance(manifest['files'], dict),
            'Refusing to replace an unmanaged menu')
    pages = {}
    folded = set()
    for item in manifest['menu']:
        require(isinstance(item, dict) and set(item) == META, 'Invalid managed page')
        pid = page_id(item['pageId'])
        require(pid.casefold() not in folded, 'Duplicate pageId')
        folded.add(pid.casefold())
        pages[pid] = item
    require(BUILTINS.keys() <= pages.keys() and set(manifest['files']) == managed_names(pages),
            'Incomplete workspace manifest')
    before = {MANIFEST: saved}
    for name, digest in manifest['files'].items():
        path = checked_file(root, name)
        if path.exists():
            raw = path.read_bytes()
            require(sha(raw.replace(b'\r\n', b'\n')) == digest, 'Workspace file was edited outside task_ops: '+name)
            before[name] = raw
    for pid, item in pages.items():
        prefix = 'pages/'+pid+'/'
        if pid in BUILTINS and prefix+'page.json' in before:
            require(json.loads(before[prefix+'page.json']) == item, 'Built-in page and menu do not match')
        if pid not in BUILTINS:
            require(prefix+'page.json' in before and prefix+'data.json' in before, 'Missing custom page source')
            source = json.loads(before[prefix+'page.json'])
            require(isinstance(source, dict) and set(source) == META | {'html'} and metadata(source) == item,
                    'Custom page and menu do not match')
            item.update(html=source['html'], data=json.loads(before[prefix+'data.json']))
        validate_page(item)
    return pages, before


def render_index(model):
    template = (ASSETS/'index.html').read_text(encoding='utf-8')
    require(template.startswith(MARKER) and all(template.count('__WORKSPACE_'+part+'__') == 1
                                               for part in ('CSS', 'JS', 'JSON')), 'Invalid workspace template')
    template = template.replace('__WORKSPACE_CSS__', (ASSETS/'style.css').read_text(encoding='utf-8'))
    template = template.replace('__WORKSPACE_JS__', (ASSETS/'runtime.js').read_text(encoding='utf-8'))
    return template.replace('__WORKSPACE_JSON__', json_text(model)).encode()


def shortcut(page):
    link = '../../index.html#'+urlencode({'pageId': page['pageId']})
    return (MARKER+'<html lang="zh-CN"><meta charset="utf-8">'
            '<meta http-equiv="refresh" content="0;url='+link+'">'
            '<title>ANS 工作台</title><a href="'+link+'">'+escape(page['title'])+'</a></html>\n').encode()


def publish(root, before, outputs, reserved):
    """Preflight the entire batch. On failure put prior bytes back, including removed pages."""
    from personnel import overlaps
    names = set(before) | set(outputs)
    targets = {}
    for name in sorted(names):
        path = checked_file(root, name)
        require(all(not overlaps(FOLDER+name, claim) for claim in reserved),
                'Workspace output overlaps a module or task: '+name)
        require(not path.exists() if name not in before else path.exists() and path.read_bytes() == before[name],
                'Refusing to replace a changed or unmanaged workspace file: '+name)
        targets[name] = path
    changes = sorted(name for name in names if name != MANIFEST
                     and before.get(name, b'').replace(b'\r\n', b'\n') != outputs.get(name))
    if before.get(MANIFEST, b'').replace(b'\r\n', b'\n') != outputs[MANIFEST]:
        changes.append(MANIFEST)
    new_dirs = {p for target in targets.values() for p in target.parents
                if p.is_relative_to(root) and not p.exists()}
    done = []
    try:
        for name in changes:
            if name in outputs:
                atomic(targets[name], outputs[name])
            else:
                targets[name].unlink()
            done.append(name)
    except OSError:
        for name in reversed(done):
            if name in before:
                atomic(targets[name], before[name])
            else:
                targets[name].unlink(missing_ok=True)
        raise
    finally:
        dirs = new_dirs if len(done) != len(changes) else {
            targets[name].parent for name in changes if name.endswith('/page.json') and name not in outputs}
        for folder in sorted(dirs, key=lambda p: -len(p.parts)):
            try:
                folder.rmdir()  # Never delete a user's extra files.
            except OSError:
                pass
    return len(changes)


def build_workspace(root, pages, menu, before, status, request):
    from workspace_data import collect_workspace
    model, contents, reserved = collect_workspace(root, status)
    if request.get('pageId') == 'whiteboard' and 'taskId' in request:
        require(any(b['taskId'] == request['taskId'] and
                    b['planRevision'] == request.get('planRevision', b['planRevision'])
                    for b in model['boards']), 'No matching task whiteboard')
    custom = {}
    for item in menu:
        if not item['builtin']:
            pid = item['pageId']
            custom[pid] = dict(item, html=pages[pid]['html'], data=pages[pid]['data'])
    model.update(menu=menu, defaultPage='project-map', schemaVersion=1, pages=custom)
    outputs = {'index.html': render_index(model)}
    for pid, page in pages.items():
        prefix = 'pages/'+pid+'/'
        source = metadata(page)
        if pid not in BUILTINS:
            source['html'] = page['html']
        outputs[prefix+'page.json'] = (json_text(source)+'\n').encode()
        outputs[prefix+'data.json'] = (json_text(contents[pid] if pid in BUILTINS else page['data'])+'\n').encode()
        outputs[prefix+'index.html'] = shortcut(page)
    manifest = dict(generator=GENERATOR, schemaVersion=1, menu=menu,
                    files={name: sha(data) for name, data in sorted(outputs.items())})
    outputs[MANIFEST] = (json_text(manifest)+'\n').encode()
    return publish(root, before, outputs, reserved), model['issues']


def route(root, pages, request):
    require(set(request) <= set(LOCATORS) and page_id(request.get('pageId')) in pages, 'Unknown page or locator')
    for name, value in request.items():
        if name == 'planRevision':
            require('taskId' in request and type(value) is int and value > 0, 'Invalid planRevision')
        elif name == 'path':
            team.exact_file(root, value)
        else:
            team.label(value, name)
    return urlencode([(key, request[key]) for key in LOCATORS if key in request])


def operate_workspace(root, command, request, status):
    root = Path(root).resolve()
    require(root.is_dir() and isinstance(request, dict) and command in COMMANDS, 'Expected workspace command and JSON object')
    with Store(root, '_team').locked(timeout=5):
        if command in EDITS:
            token = request.get('leaderToken')
            team.require_leader(root, token)
            request = {k: v for k, v in request.items() if k != 'leaderToken'}
            require(token not in json_text(request), 'Do not publish a leader credential')
        elif command != 'open-page':
            require(not request, 'Unexpected workspace parameters')
        pages, before = read_workspace(root)
        if command in EDITS:
            edit_pages(pages, command, request)
        menu = sorted(map(metadata, pages.values()), key=lambda item: item['order'])
        result = dict(status='ok', workspace=INDEX, menu=menu)
        if command == 'list-pages':
            return dict(result, pages=menu)
        fragment = route(root, pages, request) if command == 'open-page' else ''
        if 'pageId' in request:
            result['pageId'] = request['pageId']
            if request['pageId'] in pages:
                result['page'] = metadata(pages[request['pageId']])
        result['changed'], result['issues'] = build_workspace(root, pages, menu, before, status, request)
    if command in ('open-page', 'open-workspace'):
        return launch_page(root, INDEX, result, '工作台', fragment=fragment)
    return result
