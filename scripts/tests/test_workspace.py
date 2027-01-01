"""Exercise the offline workspace against real task journals and temporary projects."""
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]
from coordination_store import Rejected, Store, atomic
from task_ops import operate
import test_task_ops as task_tests
import test_team as team_tests
import workspace


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    @property
    def output(self):
        return self.root/'docs/workspace'

    def run_tool(self, command, **request):
        return operate(self.root, None, command, request)

    def authorize(self):
        self.token = self.run_tool('init-team')['leaderToken']

    def edit(self, command, **request):
        return self.run_tool(command, leaderToken=self.token, **request)

    def model(self):
        text = (self.output/'index.html').read_text(encoding='utf-8')
        return json.loads(re.search(r'<script id="workspace-data" type="application/json">(.*?)</script>', text)[1])

    def snapshot(self):
        return {p.relative_to(self.output): p.read_bytes() for p in self.output.rglob('*') if p.is_file()}

    def test_blank_project_and_routes(self):
        response = self.run_tool('init-workspace')
        self.assertEqual([m['pageId'] for m in response['menu']], list(workspace.BUILTINS))
        self.assertEqual(self.run_tool('build-workspace')['changed'], 0)
        model = self.model()
        self.assertEqual((model['tasks'], model['members']), ([], []))
        self.assertIn('<base href="../">', model['mapHtml'])
        self.assertEqual(model['boards'][0]['taskId'], None)
        self.assertFalse((self.root/'docs/whiteboard.html').exists())
        self.assertFalse((self.root/'docs/project-map.html').exists())
        for pid in workspace.BUILTINS:
            link = self.output/'pages'/pid/'index.html'
            self.assertIn('../../index.html#pageId='+pid, link.read_text(encoding='utf-8'))
        with patch('webbrowser.open_new_tab', return_value=True) as launch:
            result = self.run_tool('open-page', pageId='project-map', roleId='a', moduleId='one', featureId='two')
            launch.assert_called_once_with((self.output/'index.html').as_uri()+
                                           '#pageId=project-map&roleId=a&moduleId=one&featureId=two')
            self.assertTrue(result['opened'])
        with patch('webbrowser.open_new_tab', return_value=False):
            self.assertEqual(self.run_tool('open-workspace')['status'], 'open-failed')

    def test_custom_pages_and_menu_roundtrip(self):
        self.authorize()
        html = '<script>window.test="__WORKSPACE_JSON__ __WORKSPACE_CSS__ __WORKSPACE_JS__"</script>'
        self.edit('create-page', pageId='custom', title='自定义页', html=html, data={'text': '</script>&'})
        self.edit('create-page', pageId='arch', title='架构图', template='architecture')
        self.edit('update-page-data', pageId='arch', data={'nodes': ['客户端', '服务端']})
        self.edit('update-page', pageId='custom', title='交互原型')
        self.edit('update-menu', items=[dict(pageId='custom', group='设计', order=1),
                                        dict(pageId='arch', group='设计', order=1, title='系统设计'),
                                        dict(pageId='audit', group='质量', order=2)])
        self.assertEqual(self.run_tool('build-workspace')['changed'], 0)
        current = self.model()
        self.assertEqual([m['pageId'] for m in current['menu'][:3]], ['custom', 'arch', 'audit'])
        self.assertEqual(current['pages']['custom']['html'], html)
        self.assertEqual(current['pages']['arch']['data']['nodes'][0], '客户端')
        self.assertNotIn(html, (self.output/'index.html').read_text(encoding='utf-8'))
        self.assertNotIn(self.token.encode(), b''.join(self.snapshot().values()))
        for path, value in self.snapshot().items():
            (self.output/path).write_bytes(value.replace(b'\n', b'\r\n'))
        self.assertEqual(self.run_tool('init-workspace')['changed'], 0)
        note = self.output/'pages/custom/private.txt'
        note.write_text('keep', encoding='utf-8')
        self.edit('remove-page', pageId='custom')
        self.assertEqual(list(note.parent.iterdir()), [note])
        self.assertNotIn('custom', self.model()['pages'])
        self.assertEqual(self.run_tool('build-workspace')['changed'], 0)

    def test_authentication_and_rejected_inputs_do_not_modify_files(self):
        self.authorize()
        self.edit('create-page', pageId='one', title='One')
        snapshot = self.snapshot()
        for cmd in workspace.EDITS:
            with self.assertRaisesRegex(Rejected, 'Leader credential'):
                self.run_tool(cmd, pageId='one', leaderToken='wrong')
        for pid in ('ONE', 'con', 'AUX', 'com1', '..', 'a/b', 'x\\y', 'x:', 'a.', '__proto__', 'constructor'):
            with self.subTest(pid=pid), self.assertRaises(Rejected):
                self.edit('create-page', pageId=pid, title='Forbidden')
        for command, request in [
            ('update-page', dict(pageId='members', title='new')),
            ('update-page-data', dict(pageId='tasks', data={})),
            ('remove-page', dict(pageId='audit')),
            ('update-page', dict(pageId='one', order=True)),
            ('update-menu', dict(items=[dict(pageId='one', order=0), dict(pageId='audit', title='changed')])),
            ('update-page-data', dict(pageId='one', data={'x': [{'schedulerToken': 'secret'}]})),
            ('update-page', dict(pageId='one', html=self.token)),
        ]:
            with self.subTest(cmd=command), self.assertRaises(Rejected):
                self.edit(command, **request)
        self.assertEqual(self.snapshot(), snapshot)

    def test_unmanaged_changed_and_linked_files_are_protected(self):
        self.authorize()
        path = self.output/'pages/tasks/data.json'
        path.parent.mkdir(parents=True)
        path.write_text('manual', encoding='utf-8')
        with self.assertRaisesRegex(Rejected, 'unmanaged'):
            self.run_tool('init-workspace')
        self.assertEqual(len(self.snapshot()), 1)
        path.unlink()
        self.edit('create-page', pageId='other', title='Other')
        data = self.output/'pages/other/data.json'
        alias = self.root/'linked'
        os.link(data, alias)
        with self.assertRaisesRegex(Rejected, 'regular'):
            self.edit('remove-page', pageId='other')
        alias.unlink()
        data.write_text('manual change', encoding='utf-8')
        for command in ('remove-page', 'update-page-data'):
            with self.assertRaisesRegex(Rejected, 'edited'):
                self.edit(command, pageId='other')
        self.assertEqual(data.read_text(encoding='utf-8'), 'manual change')

    def test_hand_edited_menu_does_not_override_builtin_metadata(self):
        self.run_tool('init-workspace')
        menu = self.output/'menu.json'
        content = json.loads(menu.read_bytes())
        content['menu'][0]['group'] = 'Edited without the leader command'
        menu.write_text(json.dumps(content), encoding='utf-8')
        before = self.snapshot()
        with self.assertRaisesRegex(Rejected, 'menu do not match'):
            self.run_tool('build-workspace')
        self.assertEqual(before, self.snapshot())

    def test_source_roots_module_and_task_reservations(self):
        self.authorize()
        member = team_tests.example()
        member['modules'][0]['writeSet'].append('docs/workspace/pages/busy/data.json')
        self.edit('create-member', member=member)
        with self.assertRaisesRegex(Rejected, 'overlaps'):
            self.edit('create-page', pageId='busy', title='Blocked')
        self.assertFalse(self.output.exists())
        for source in ('docs', 'DOCS/WORKSPACE/', 'docs/./workspace'):
            (self.root/'.ans/project.json').write_text(json.dumps({'sourceRoots': [source]}), encoding='utf-8')
            with self.assertRaisesRegex(Rejected, 'source root'):
                self.run_tool('build-workspace')
        fixture = self.real_task()
        store = Store(self.root, fixture.task)
        bundle = store.load()
        bundle['plan']['nodes'][0]['writeSet'] = ['docs/workspace/index.html']
        store.commit(bundle, 'assigned', 'Reserve output', 'a')
        with self.assertRaisesRegex(Rejected, 'overlaps'):
            self.run_tool('build-workspace')
        bundle['plan']['nodes'][0].update(writeSet=['src/a.py'], readSet=['docs/workspace/index.html'])
        bundle['state']['nodes'][0].update(active=True, workerId='worker-a', attemptId='a-1')
        store.commit(bundle, 'assigned', 'Reserve input', 'a')
        with self.assertRaisesRegex(Rejected, 'overlaps'):
            self.run_tool('build-workspace')

    def test_malformed_role_never_masks_other_workspace_reservations(self):
        self.run_tool('init-workspace')
        config = self.root/'.ans/project.json'
        malformed = {'broken': {'writeFiles': None}}
        owner = {'owner': {'writeFiles': ['docs/workspace/index.html']}}
        before = self.snapshot()
        for roles in (malformed | owner, owner | malformed,
                      {'mixed': {'writeFiles': [None, 'docs/workspace/index.html']}}):
            with self.subTest(roles=roles):
                config.write_text(json.dumps({'roles': roles}), encoding='utf-8')
                with self.assertRaisesRegex(Rejected, 'overlaps'):
                    self.run_tool('build-workspace')
                self.assertEqual(self.snapshot(), before)
        config.write_text(json.dumps({'roles': malformed}), encoding='utf-8')
        result = self.run_tool('build-workspace')
        self.assertTrue(any(i['code'] == 'invalid-workspace-config' and i.get('roleId') == 'broken'
                            for i in result['issues']))

    def test_transaction_rolls_back_after_an_io_error(self):
        self.authorize()
        self.edit('create-page', pageId='other', title='Other')
        before = self.snapshot()

        def fail_manifest(path, data):
            if path.name == 'menu.json':
                raise OSError('interrupted final write')
            atomic(path, data)

        with patch('workspace.atomic', side_effect=fail_manifest):
            with self.assertRaises(OSError):
                self.edit('remove-page', pageId='other')
            self.assertEqual(self.snapshot(), before)
            with self.assertRaises(OSError):
                self.edit('create-page', pageId='new', title='New')
            self.assertEqual(self.snapshot(), before)
            self.assertFalse((self.output/'pages/new').exists())

    def real_task(self):
        fixture = task_tests.TaskOpsTests()
        self.addCleanup(fixture.doCleanups)
        fixture.setUp()
        self.root = fixture.root
        return fixture

    def test_verified_tasks_busy_queue_and_original_whiteboard(self):
        fixture = self.real_task()
        assignment = fixture.dispatch()
        fixture.use_task('second')
        fixture.op('dispatch', {'nodeId': 'a'})
        original = {p: p.read_bytes() for p in (self.root/'docs').rglob('*') if p.is_file()}
        with patch('webbrowser.open_new_tab', return_value=True):
            opened = self.run_tool('open-page', pageId='whiteboard', taskId='case', planRevision=1)
        self.assertTrue(opened['url'].endswith('#pageId=whiteboard&taskId=case&planRevision=1'))
        self.assertTrue(all(path.read_bytes() == data for path, data in original.items()))
        self.assertTrue(fixture.op('status')['state']['whiteboardCurrent'])
        model = self.model()
        self.assertEqual([t['nodes'][0]['status'] for t in model['tasks']], ['running', 'queued'])
        member = next(m for m in model['members'] if m['roleId'] == 'a')
        self.assertEqual(member['active']['taskId'], 'case')
        self.assertEqual(member['queue'][0]['taskId'], 'second')
        self.assertEqual(len(model['boards']), 3)
        for secret in (assignment['token'], fixture.acceptance, fixture.scheduler,
                       'assignmentCredentialHash', 'schedulerCredentialHash'):
            self.assertNotIn(secret.encode(), b''.join(self.snapshot().values()))
        fixture.use_task('case')
        fixture.complete(assignment)
        self.run_tool('build-workspace')
        self.assertTrue(self.model()['tasks'][0]['nodes'][0]['currentAcceptanceValid'])
        fixture.put('src/a.py', 'new implementation')
        self.run_tool('build-workspace')
        self.assertFalse(self.model()['tasks'][0]['nodes'][0]['currentAcceptanceValid'])

    def test_corrupt_records_and_untrusted_markup_are_never_copied(self):
        fixture = self.real_task()
        path = Store(self.root, fixture.task).document
        path.write_bytes(path.read_bytes()+b'private history')
        board = self.root/'docs/communication/whiteboards/case-r1.html'
        board.write_bytes(board.read_bytes()+b'<script>untrusted()</script>')
        fixture.put('docs/project-map.html', 'untrusted map')
        result = self.run_tool('build-workspace')
        self.assertTrue({'invalid-task', 'invalid-whiteboard'} <= {i['code'] for i in result['issues']})
        self.assertFalse(self.model()['tasks'])
        for message in (b'private history', b'untrusted()', b'untrusted map'):
            self.assertNotIn(message, b''.join(self.snapshot().values()))


if __name__ == '__main__':
    unittest.main()
