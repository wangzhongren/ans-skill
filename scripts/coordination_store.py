"""Single-writer, Git-readable task records with a verifiable event history."""
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import stat
import tempfile
import time
from urllib.parse import quote


class Rejected(ValueError):
    pass


def now():
    return datetime.now(timezone.utc).isoformat()


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def sha(value):
    return hashlib.sha256(value).hexdigest()


def is_link(path):
    if os.name != 'nt':
        return path.is_symlink()
    # Path.is_junction() is only available from Python 3.12.
    try:
        return path.lstat().st_reparse_tag in (stat.IO_REPARSE_TAG_SYMLINK, stat.IO_REPARSE_TAG_MOUNT_POINT)
    except (FileNotFoundError, NotADirectoryError):
        return False
    except OSError as exc:
        if exc.winerror == 123:  # ERROR_INVALID_NAME, e.g. a wildcard in a scope
            raise Rejected('Invalid Windows path: '+str(path)) from exc
        raise


def safe(root, relative):
    if not isinstance(relative, str) or not relative or '\\' in relative or ':' in relative:
        raise Rejected('Expected a project-relative path')
    path = Path(relative)
    if path.is_absolute() or any(part in {'.', '..'} for part in relative.split('/')):
        raise Rejected('Path traversal is forbidden: '+relative)
    resolved = root/path
    if any(is_link(parent) for parent in [resolved, *resolved.parents] if parent.is_relative_to(root)):
        raise Rejected('Symlink path is forbidden: '+relative)
    if not resolved.resolve().is_relative_to(root) or (os.name == 'nt' and resolved.resolve() != resolved):
        raise Rejected('Path escapes project')
    return resolved


def file_hash(root, relative):
    path = safe(root, relative)
    if not path.exists():
        return None
    if not path.is_file():
        raise Rejected('Expected a file: '+relative)
    return sha(path.read_bytes())


def external_file_hash(path):
    """Hash a read-only skill reference outside the project (built-in roles)."""
    candidate = Path(path)
    if not candidate.is_absolute():
        raise Rejected('Expected an absolute skill reference path: '+str(path))
    if any(is_link(part) for part in [candidate, *candidate.parents]):
        raise Rejected('Symlink path is forbidden: '+str(path))
    if not candidate.is_file():
        raise Rejected('Expected a file: '+str(path))
    return sha(candidate.read_bytes())


def private_directory(directory):
    """Restrict the directory before creating any temporary snapshot inside it."""
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name != 'nt':
        directory.chmod(0o700)
        return

    # Reapply the Windows mkdir(0700) ACL for existing folders and Python < 3.13.
    # Only SYSTEM, Administrators and the owner have access. Children inherit it.
    import ctypes as ct
    advapi = ct.WinDLL('advapi32', use_last_error=True)
    sddl = 'D:P(A;OICI;FA;;;SY)(A;OICI;FA;;;BA)(A;OICI;FA;;;OW)'
    descriptor = ct.c_void_p()
    if not advapi.ConvertStringSecurityDescriptorToSecurityDescriptorW(sddl, 1, ct.byref(descriptor), None):
        raise ct.WinError(ct.get_last_error())
    try:
        present, defaulted, acl = ct.c_int(), ct.c_int(), ct.c_void_p()
        if not advapi.GetSecurityDescriptorDacl(descriptor, ct.byref(present), ct.byref(acl), ct.byref(defaulted)):
            raise ct.WinError(ct.get_last_error())
        if not present.value or not acl.value:
            raise OSError('Missing private snapshot DACL')
        # SE_FILE_OBJECT, PROTECTED_DACL_SECURITY_INFORMATION | DACL_SECURITY_INFORMATION
        status = advapi.SetNamedSecurityInfoW(str(directory), 1, 0x80000004, None, None, acl, None)
        if status:
            raise ct.WinError(status)
    finally:
        ct.windll.kernel32.LocalFree(descriptor)


def atomic(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix='.'+path.name)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(value); stream.flush(); os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def task_id_valid(task):
    return isinstance(task, str) and bool(task) and all(c in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_' for c in task)


def display(value):
    return str(value).replace('|', '\\|').replace('\n', ' ').replace('\r', ' ').replace('<', '&lt;').replace('>', '&gt;')


MARKER = b'\n<!-- ANS-TASK-EVENTS-V1\n'
END_MARKER = b'\nANS-TASK-EVENTS-END -->\n'


def task_heading(task):
    return '# 任务：'+display(task)+'\n\n任务记录由 `task_ops` 生成。修改需求、设计或权限后，使用对应命令更新；不要手工改状态。'


def looks_like_task_page(path):
    """Leave prose alone, but still validate a damaged or truncated generated page."""
    raw = path.read_bytes().replace(b'\r\n', b'\n')
    return (raw.startswith(task_heading(path.stem).encode()) or raw.startswith(MARKER.strip())
            or MARKER.rstrip() in raw or raw.endswith(END_MARKER))


def task_page(bundle, events):
    plan = bundle['plan']; state = bundle['state']; task = plan['taskId']
    rows = [
        task_heading(task), '',
        '需求：`'+display(plan['requirement']['path'])+'`（'+display(plan['requirement']['version'])+'）',
        '设计：`'+display(plan['design']['path'])+'`（'+display(plan['design']['version'])+'）',
        '状态版本：'+str(state['stateRevision'])+' · 最新事件：'+str(state['lastEventSeq']), '',
        '## 步骤', '',
        '| 步骤 | 负责角色 | 当前状态 | 前置步骤 | 最近反馈 |',
        '| --- | --- | --- | --- | --- |',
    ]
    for planned, current in zip(plan['nodes'], state['nodes']):
        dependencies = ', '.join(planned.get('dependsOn', [])) or '无'
        report = current.get('latestReport', {}).get('summary', '')
        owner = planned['roleId']
        if current.get('roleName') and planned['roleName'] != owner:
            owner = planned['roleName']+' ('+owner+')'
        if 'member' in planned.get('roleHashes', {}):
            owner = ' / '.join([owner, planned['moduleName'], planned['featureName']])
        rows.append('| '+' | '.join(display(value) for value in [
            planned['nodeId'], owner, current['status'], dependencies, report,
        ])+' |')
    if state.get('schemaVersion') == 2:
        briefing = state.get('whiteboardBriefing')
        if briefing:
            rows.extend(['', '## 客户白板讲解', '', '问题 · '+display(briefing['problem']), '',
                         ('设计方案' if briefing['solutionType']=='design' else '改动方案')+' · '+display(briefing['solution']), '',
                         '白板 · `'+display(briefing['path'])+'` · r'+str(briefing['planRevision']), '',
                         '讲解记录 · '+display(briefing['reference'])])
        approval = state.get('planAcceptance', {})
        rows.extend(['', '## 独立验收', '', '提交时任务完成：'+('是' if state.get('taskComplete') else '否')+'（当前有效性以 task_ops status 为准）', '计划预检：'+('已有记录' if approval else '待独立验收'), '标准：'+display(approval.get('criteria', {}).get('path', '未指定')), '', '| 步骤 | 结论 | 验收角色 | 说明 |', '| --- | --- | --- | --- |'])
        for current in state['nodes']:
            acceptance = current.get('acceptance', {})
            rows.append('| '+' | '.join(display(value) for value in [current['nodeId'], acceptance.get('verdict', '待验收'), acceptance.get('acceptedBy', ''), acceptance.get('summary', '')])+' |')
    rows.extend(['', '## 变化记录', '', '| 序号 | 时间 | 变化 | 说明 |', '| --- | --- | --- | --- |'])
    for event in events:
        rows.append('| '+' | '.join(display(value) for value in [
            event['seq'], event['receivedAt'], event['kind'], event['summary'],
        ])+' |')
    rows.extend(['', '机器记录保存在下面的固定区块，供程序核对事件顺序和版本。', ''])
    visible = '\n'.join(rows).encode()
    payload = b'\n'.join(encoded(event).replace(b'-->', b'--\\u003e') for event in events)
    return visible+MARKER+payload+END_MARKER


def read_task_page(path, expected_task=None):
    # Git may check out text as CRLF on Windows; the event hashes cover data, not line endings.
    raw = path.read_bytes().replace(b'\r\n', b'\n')
    if raw.count(MARKER) != 1 or not raw.endswith(END_MARKER):
        raise Rejected('Task record is incomplete or has merge conflicts: '+str(path))
    _, encoded_events = raw.split(MARKER, 1)
    encoded_events = encoded_events[:-len(END_MARKER)]
    if not encoded_events:
        raise Rejected('Task record has no events')
    events = []; previous = None
    try:
        for line in encoded_events.split(b'\n'):
            event = json.loads(line)
            signature = event.pop('hash', None)
            if (not isinstance(event, dict) or event.get('seq') != len(events)+1
                    or (expected_task is not None and event.get('taskId') != expected_task)
                    or event.get('previousHash') != previous or sha(encoded(event)) != signature):
                raise Rejected('Invalid task event sequence or hash chain')
            event['hash'] = signature; events.append(event); previous = signature
    except (UnicodeError, ValueError, TypeError, AttributeError) as exc:
        raise Rejected('Invalid task event: '+str(path)) from exc
    bundle = events[-1].get('after')
    if not isinstance(bundle, dict) or not isinstance(bundle.get('plan'), dict) or not isinstance(bundle.get('state'), dict):
        raise Rejected('Task record has no current plan and state')
    if (bundle['plan'].get('taskId') != events[-1].get('taskId')
            or bundle['state'].get('taskId') != events[-1].get('taskId')
            or bundle['state'].get('lastEventSeq') != len(events)):
        raise Rejected('Task record and event history disagree')
    if raw != task_page(bundle, events):
        raise Rejected('Task record was edited outside task_ops or has merge conflicts: '+str(path))
    return bundle, events


class Store:
    def __init__(self, root, task):
        self.root = Path(root).resolve()
        if not task_id_valid(task):
            raise Rejected('Task ID must use letters, digits, hyphens or underscores')
        self.task = task
        self.folder = safe(self.root, '.ans/runtime/'+task)
        self.document = safe(self.root, 'docs/scheduling/'+task+'.md')

    @contextmanager
    def locked(self, timeout=0):
        """Wait only for lock acquisition. Never replay a command or a failed commit."""
        self.folder.mkdir(parents=True, exist_ok=True)
        ignore_path = safe(self.root, '.ans/runtime/.gitignore')
        if not ignore_path.exists():
            atomic(ignore_path, b'*\n')
        lock_path = safe(self.root, (self.folder/'.lock').relative_to(self.root).as_posix())
        deadline = time.monotonic() + timeout
        with lock_path.open('a+b', buffering=0) as handle:
            while True:
                try:
                    if os.name == 'nt':
                        import msvcrt
                        if handle.seek(0, os.SEEK_END) == 0:
                            handle.write(b'0')
                        handle.seek(0); msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                    else:
                        import fcntl
                        fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except OSError as exc:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise Rejected('Another coordinator operation is active') from exc
                    time.sleep(min(0.025, remaining))
            try:
                yield self
            finally:
                if os.name == 'nt':
                    handle.seek(0); msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)

    def journal(self):
        safe(self.root, self.document.relative_to(self.root).as_posix())
        if not self.document.exists():
            return []
        _, events = read_task_page(self.document, self.task)
        return events

    def load(self, recover=False):
        safe(self.root, self.document.relative_to(self.root).as_posix())
        if not self.document.exists():
            plan_file = safe(self.root, 'docs/scheduling/'+self.task+'/plan.json')
            state_file = safe(self.root, 'docs/scheduling/'+self.task+'/state.json')
            if plan_file.is_file() and state_file.is_file():
                return {'plan': json.loads(plan_file.read_bytes()), 'state': json.loads(state_file.read_bytes())}
            raise Rejected('Task not initialized; older JSON task directories are read-only')
        bundle, _ = read_task_page(self.document, self.task)
        return json.loads(json.dumps(bundle))

    def materialize(self, bundle, events=None):
        if events is None:
            events = self.journal()
        atomic(self.document, task_page(bundle, events))

    def commit(self, bundle, kind, summary, node=None, extra=None):
        events = self.journal(); seq = len(events)+1
        state = bundle['state']
        if state.get('schemaVersion') == 2:
            state['taskComplete'] = self.derive(bundle) if hasattr(self, 'derive') else False
        state['stateRevision'] = seq; state['lastEventSeq'] = seq; state['updatedAt'] = now()
        state['planRevision'] = bundle['plan']['planRevision']
        event = {'seq': seq, 'eventId': self.task+'-'+str(seq), 'taskId': self.task, 'kind': kind,
                 'summary': summary, 'receivedAt': now(), 'previousHash': events[-1]['hash'] if events else None, 'after': bundle}
        if state.get('schemaVersion') == 2:
            event['producer'] = getattr(self, 'producer', {'roleId': 'unknown'})
        if node is not None:
            event['nodeId'] = node
        if extra:
            event['detail'] = extra
        event['hash'] = sha(encoded(event))
        events.append(event)
        self.materialize(bundle, events)
        return {'status': 'ok', 'stateRevision': seq, 'eventId': event['eventId']}
