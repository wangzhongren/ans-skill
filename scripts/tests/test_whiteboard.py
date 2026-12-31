"""Offline briefing and safe rendering for the leader's whiteboard."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from coordination_store import Rejected, file_hash
from task_ops import operate
from whiteboard import read_page


class BoardTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.path = self.root/'docs/whiteboard.html'

    def test_safe_generation_reopen_and_fallback(self):
        raw = '</script><script>unsafe()</script>'
        req = dict(problem=raw, solution='先保存再退出', steps=['读取内容', {'title':'保存', 'otherwise':'重试'}])
        report = operate(self.root, None, 'whiteboard', req)
        self.assertEqual(file_hash(self.root,report['whiteboard']),report['whiteboardSha256'])
        self.assertNotIn(raw, self.path.read_text(encoding='utf-8'))
        self.assertEqual(read_page(self.path)[1]['board']['problem'],raw)
        with patch('webbrowser.open_new_tab', return_value=False) as browser:
            reopened = operate(self.root, None, 'open-whiteboard', {})
            browser.assert_called_once_with(self.path.as_uri())
        self.assertEqual(reopened['whiteboardSha256'], report['whiteboardSha256'])
        self.assertFalse(reopened['opened'])
        self.assertFalse((self.root/'.ans').exists())

    def test_reject_unsafe_or_unrelated_input(self):
        for invalid in ({'url':'outside'}, {'output':'src/x.py'}, {'schedulerToken':'secret'},
                        {'steps':[{'other':'oops'}]}, {'criteria':'not a list'}, {'flowId':'absent'}):
            with self.subTest(request=invalid), self.assertRaises(Rejected):
                operate(self.root, None, 'whiteboard', invalid)
        self.assertFalse(self.path.exists())
        self.path.parent.mkdir()
        self.path.write_text('personal whiteboard',encoding='utf-8')
        with patch('webbrowser.open_new_tab') as opener, self.assertRaises(Rejected):
            operate(self.root, None, 'open-whiteboard', {})
        opener.assert_not_called()
        self.assertEqual(self.path.read_text(), 'personal whiteboard')

    def test_import_flow_from_a_member(self):
        folder=self.root/'role-cards/tester'
        folder.mkdir(parents=True)
        (folder/'role-card.md').write_text('# Tester',encoding='utf8')
        (folder/'boundary.md').write_text('## Section 1\n| file | `tests/test.py` | checks |',encoding='utf8')
        feature=dict(featureId='save',featureName='保存',description='保留工单内容',flowId='FLOW-SAVE',flow=['输入','保存'])
        module=dict(moduleId='draft',moduleName='草稿',features=[feature],writeSet=['tests/test.py'])
        (folder/'member.json').write_text(json.dumps(dict(roleId='tester',roleName='Tester',modules=[module])))
        operate(self.root, None, 'whiteboard', {'flowId':'FLOW-SAVE','problem':'关闭时工单丢失'})
        board=read_page(self.path)[1]['board']
        self.assertEqual(board['solution'],'保留工单内容')
        self.assertEqual(board['steps'],[dict(title='输入'),dict(title='保存')])
        self.assertEqual(board['title'],'保存')
