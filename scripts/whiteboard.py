"""Render a local briefing and pin the version explained to the customer."""
import json
from pathlib import Path
import re

from coordination_store import atomic, file_hash, now, safe, sha
from project_map import launch_page
from team import file_key, module_files, require, roster

COMMANDS = ('whiteboard', 'open-whiteboard')
TEMPLATE = Path(__file__).resolve().parents[1]/'assets/whiteboard/index.html'
MARKER = '<!doctype html>\n<!-- ANS whiteboard v1 -->\n'
FIELDS = {'title', 'problem', 'solution', 'solutionType', 'steps', 'criteria', 'questions', 'flowId'}


def output_path(plan):
    if not plan:
        return 'docs/whiteboard.html'
    return f"docs/communication/whiteboards/{plan['taskId']}-r{plan['planRevision']}.html"


def text(value):
    require(isinstance(value, str) and value.strip(), 'Expected nonempty whiteboard text')
    return value.strip()


def normalize(request, members, bound):
    require(isinstance(request, dict) and set(request) <= FIELDS, 'Unknown whiteboard fields')
    board = dict(request)
    if 'flowId' in board:
        fid = text(board['flowId']).casefold()
        hits = [item for r in members for m in r['modules'] for item in [m, *m['features']]
                if item.get('flowId', '').casefold() == fid]
        require(len(hits) == 1, 'Unknown or ambiguous flowId')
        item = hits[0]
        board['flowId'] = item['flowId']
        board.setdefault('title', item.get('featureName') or item.get('moduleName'))
        board.setdefault('solution', item['description'])
        board.setdefault('steps', item.get('flow', []))
    board.setdefault('title', '需求白板')
    board.setdefault('solutionType', 'change')
    require(board['solutionType'] in ('change', 'design'), 'Expected change or design')
    for field in ('title', 'problem', 'solution'):
        board[field] = text(board[field]) if field in board else ''
    if bound:
        require(board['problem'] and board['solution'] and board['problem'] != board['solution'],
                'Explain the customer problem and the proposed change or design on the whiteboard')
    for key in ('steps', 'criteria', 'questions'):
        require(isinstance(board.setdefault(key, []), list), 'Expected a list for '+key)
    for key in ('criteria', 'questions'):
        board[key] = [text(line) for line in board[key]]
    steps = []
    for step in board['steps']:
        if isinstance(step, str):
            step = {'title': step}
        require(isinstance(step, dict) and 'title' in step and set(step) <= {'title','detail','otherwise'},
                'Expected step title and optional detail or otherwise')
        steps.append({k: text(v) for k, v in step.items()})
    board['steps'] = steps
    return board


def page(data):
    template = TEMPLATE.read_text(encoding='utf-8')
    require(template.startswith(MARKER) and template.count('__BOARD_JSON__') == 1, 'Invalid whiteboard template')
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    return template.replace('__BOARD_JSON__', payload).encode('utf-8')


def read_page(target):
    require(target.is_file() and target.stat().st_nlink == 1, 'Expected a generated whiteboard')
    raw = target.read_bytes().replace(b'\r\n', b'\n')
    source = raw.decode('utf-8')
    match = re.search(r'<script id="board-data" type="application/json">(.*?)</script>', source)
    require(source.startswith(MARKER) and match, 'Refusing to replace a non-generated whiteboard')
    data = json.loads(match[1])
    require(isinstance(data, dict) and isinstance(data.get('board'), dict), 'Invalid whiteboard data')
    return raw, data


def generate(root, command, request, plan=None, plan_hash=None):
    path = output_path(plan)
    target = safe(root, path)
    members = [m for m, _ in roster(root)]
    require(all(file_key(path) not in {file_key(p) for p in module_files(m)} for m in members),
            'Refusing to replace a module file')
    if plan:
        require(all(file_key(p) != file_key(path) for node in plan['nodes'] for p in node['writeSet']),
                'Whiteboard overlaps assignment')
    previous, saved = read_page(target) if target.exists() else (None, {})
    if not request and saved:
        require(saved.get('planHash') == plan_hash, 'Regenerate this whiteboard for the current plan')
        request = saved['board']
        request = {k:v for k,v in request.items() if v != ''}
    board = normalize(request, members, bool(plan))
    data = dict(project=root.name, board=board, planHash=plan_hash)
    if plan:
        data.update(taskId=plan['taskId'], planRevision=plan['planRevision'],
                    requirement=plan['requirement']['version'], design=plan['design']['version'])
    raw = page(data)
    if previous != raw:
        atomic(target, raw)
    result = dict(status='ok', whiteboard=path, whiteboardSha256=sha(raw))
    if plan:
        result['planRevision'] = plan['planRevision']
    if command == 'open-whiteboard':
        return launch_page(root, path, result, '白板')
    return result


def receipt(root, plan, plan_hash, request):
    require(type(request.get('planRevision')) is int and request['planRevision'] == plan['planRevision'],
            'Stale whiteboard planRevision')
    reference = text(request.get('reference'))
    require(not (reference.startswith('<') and reference.endswith('>')),
            'Replace the placeholder with an actual customer walkthrough reference')
    path = output_path(plan)
    raw, data = read_page(safe(root, path))
    require(data.get('planHash') == plan_hash and data.get('taskId') == plan['taskId']
            and data.get('planRevision') == plan['planRevision'], 'Whiteboard belongs to another plan')
    require(request.get('whiteboardSha256') == sha(raw) and raw == page(data), 'Whiteboard changed; present it again')
    board = normalize(data['board'], [r for r, _ in roster(root)], True)
    return dict(path=path, sha256=sha(raw), planHash=plan_hash, planRevision=plan['planRevision'],
                problem=board['problem'], solution=board['solution'], solutionType=board['solutionType'],
                reference=reference, recordedAt=now())


def require_briefing(root, bundle, plan_hash):
    record = bundle['state'].get('whiteboardBriefing')
    plan = bundle['plan']
    require(record and record['planHash'] == plan_hash and record['path'] == output_path(plan)
            and all(file_hash(root, plan[key]['path']) == plan[key]['sha256'] for key in ('requirement','design'))
            and sha(read_page(safe(root, record['path']))[0]) == record['sha256'],
            'Current whiteboard briefing required: present the problem and solution, then record-briefing')
