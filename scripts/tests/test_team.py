"""Exercise the public CLI in a fresh project, including mixed legacy and named members."""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from coordination_store import Rejected, file_hash, sha
from task_ops import operate, preflight_role
from team import boundary_paths

CLI = Path(__file__).resolve().parents[1]/'task_ops.py'


def example():
    return {
        'roleId': 'tickets', 'roleName': '工单开发', 'group': '客服组',
        'modules': [
            {'moduleId': 'draft', 'moduleName': '草稿',
             'writeSet': ['src/save.py', 'src/load.py'],
             'features': [{'featureId': 'save', 'featureName': '保存草稿'},
                          {'featureId': 'load', 'featureName': '打开草稿'}]},
            {'moduleId': 'publish', 'moduleName': '发布', 'writeSet': ['src/post.py'],
             'features': [{'featureId': 'post', 'featureName': '提交工单'}]}
        ]}


class TeamTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.token = operate(self.root, None, 'init-team', {})['leaderToken']

    def put(self, path, value):
        dest = self.root/path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(value, encoding='utf-8')
        return dest

    def create(self, member=None):
        return operate(self.root, None, 'create-member',
                       {'leaderToken': self.token, 'member': member or example()})

    def cli(self, cmd, data, code=0, task=None):
        argv = [sys.executable, str(CLI), '--root', str(self.root), cmd, '--request', '-']
        if task:
            argv.extend(['--task', task])
        result = subprocess.run(argv, capture_output=True, input=json.dumps(data, ensure_ascii=False),
                                encoding='utf-8', env={**os.environ, 'PYTHONIOENCODING': 'gbk'})
        self.assertEqual(code, result.returncode, result.stderr+result.stdout)
        return json.loads(result.stdout)

    def test_cli_leader_only_and_nonoverwrite(self):
        request = {'leaderToken': 'not-the-leader', 'member': example()}
        self.cli('create-member', request, 2)
        self.assertFalse((self.root/'角色卡').exists())
        self.cli('init-team', {}, 2)
        request['leaderToken'] = self.token
        r = self.cli('create-member', request)
        self.assertEqual(r['role']['writeFiles'], ['src/save.py', 'src/load.py', 'src/post.py'])
        folder = self.root/'角色卡/tickets'
        self.assertTrue((folder/'docs/feature/draft/save.md').is_file())
        self.assertTrue((folder/'docs/feature/publish/post.md').is_file())
        self.assertIn('打开草稿', (folder/'feature-map.md').read_text(encoding='utf8'))
        self.assertEqual(json.loads((folder/'member.json').read_text(encoding='utf8')), example())
        for path in r['role']['writeFiles']+r['roleDefinition']['requiredWorkDocuments']:
            self.assertIn(path, boundary_paths(self.root, r['role']['boundary']))
            self.assertIn(path, (folder/'boundary.yaml').read_text(encoding='utf8'))
        self.assertFalse((self.root/'.ans/project.json').exists())
        self.assertFalse((self.root/'src').exists())
        self.put('角色卡/tickets/memo.md', 'keep')
        self.cli('create-member', request, 2)
        self.assertEqual((folder/'memo.md').read_text(encoding='utf8'), 'keep')
        entries = self.cli('list-members', {})
        self.assertEqual(entries['members'][0]['roleName'], '工单开发')
        self.assertNotIn(self.token, json.dumps(entries))
        self.assertNotIn(self.token, (self.root/'.ans/leader.json').read_text())

    def test_missing_and_duplicate_data(self):
        for key, invalid in [('roleId', '../bad'), ('roleId', 'leader'), ('roleName', ' '),
                             ('roleName', 'bad\nname'), ('modules', []), ('modules', 'draft')]:
            with self.subTest(key=key), self.assertRaises(Rejected):
                self.create({**example(), key: invalid})
        for key, invalid in [('moduleId', 'publish'), ('moduleId', '../name'), ('writeSet', []),
                             ('writeSet', ['src/post.py']), ('features', []),
                             ('features', [example()['modules'][0]['features'][0]]*2)]:
            member = example()
            member['modules'][0][key] = invalid
            with self.subTest(key=key), self.assertRaises(Rejected):
                self.create(member)
        self.assertFalse((self.root/'角色卡/tickets').exists())

    def test_reject_nonfiles_and_governance(self):
        for path in ('../out', '/absolute', 'src/', './src/a', 'src/*.py', 'src/a|b',
                     '.git/config', '.ans/project.json', '角色卡/tickets/member.json',
                     '角色卡/other/memo.md', 'docs/scheduling/task.md'):
            member = example()
            member['modules'][0]['writeSet'] = [path]
            with self.subTest(path=path), self.assertRaises(Rejected):
                self.create(member)

    def test_legacy_discovery_and_ownership(self):
        card = self.put('role-cards/older/role-card.md', '# 旧组员\n**角色 ID (`roleId`):** `old-id`')
        original = card.read_bytes()
        self.put('role-cards/older/boundary.md', '# Section 1\n| file | `src/common/tools/` | own |\n')
        self.create()
        members = operate(self.root, None, 'list-members', {})['members']
        self.assertTrue(members[0]['legacy'])
        self.assertEqual(members[0]['roleId'], 'old-id')
        self.assertEqual(members[0]['roleName'], '旧组员')
        self.assertEqual(card.read_bytes(), original)
        self.assertTrue((self.root/'role-cards/tickets/member.json').exists())
        with self.assertRaisesRegex(Rejected, 'already owned'):
            self.create({**example(), 'roleId': 'another'})
        with self.assertRaisesRegex(Rejected, 'Duplicate roleId'):
            self.create({**example(), 'roleId': 'old-id'})
        other = example()
        other['roleId'] = 'new'
        other['modules'][0]['writeSet'] = ['src/common/tools/add.py']
        with self.assertRaisesRegex(Rejected, 'already owned'):
            self.create(other)

    def test_registered_legacy_name_and_custom_paths(self):
        self.put('special/entry.md', '# 历史名称')
        self.put('special/grants.md', '# Section 1\n| file | `src/post.py` | own |')
        config = {'roles': {'custom': {'card': 'special/entry.md', 'boundary': 'special/grants.md',
                                       'roleName': '已有组员', 'checks': {'private': {}}}}}
        self.put('.ans/project.json', json.dumps(config))
        row, = self.cli('list-members', {})['members']
        self.assertEqual((row['roleId'], row['roleName']), ('custom', '已有组员'))
        self.assertNotIn('checks', row)
        with self.assertRaisesRegex(Rejected, 'already owned'):
            self.create()
        member = example()
        member['modules'][1]['writeSet'] = ['special/grants.md']
        with self.assertRaisesRegex(Rejected, 'already owned'):
            self.create(member)

    def project(self):
        result = self.create()
        self.put('req.md', 'req')
        self.put('design.md', 'design')
        self.put('criteria.md', 'criteria')
        self.put('src/save.py', 'saved')
        self.put('old/card.md', '# 验收组员')
        self.put('old/boundary.md', '# Section 1\n')
        self.acceptance = 'independent-test-credential-'+'a'*32
        authority = dict(roleId='judge', card='old/card.md', boundary='old/boundary.md',
                         criteriaFiles=['criteria.md'], credentialHash=sha(self.acceptance.encode()))
        for key in ('card', 'boundary'):
            authority[key+'Sha256'] = file_hash(self.root, authority[key])
        worker = dict(result['role'], operations=['edit'], autoDispatch=True,
                      checks={'ok': {'argv': [sys.executable, '-c', 'print(1)']}})
        self.config = dict(schemaVersion=1, roles={'tickets': worker}, schedulerRoleId='leader',
                           acceptanceAuthority=authority, designFiles=['design.md'])
        self.node = dict(nodeId='edit', roleId='tickets', operation='edit', writeSet=['src/save.py'],
                         moduleId='draft', featureId='save', checks=['ok'])
        self.plan = dict(schemaVersion=1, taskId='case', nodes=[self.node],
                         requirement=dict(path='req.md', version='1'), design=dict(path='design.md', version='1'))
        return result['roleDefinition']

    def init_request(self):
        self.put('.ans/project.json', json.dumps(self.config))
        return dict(approvedConfigSha256=file_hash(self.root, '.ans/project.json'), plan=self.plan)

    def test_preflight_checks_module_scope_and_legacy_definition(self):
        definition = self.project()
        definition.update(apiSpec='not-applicable', apiSpecReason='Internal only')
        built_in = dict(kind='built-in', card=str(self.root/'design.md'), boundary=str(self.root/'req.md'))
        judge = dict(card='old/card.md', boundary='old/boundary.md', apiSpec='not-applicable',
                     apiSpecReason='Judgment only', requiredWorkDocuments=['old/'+n for n in
                                  ['memo.md', 'feature-map.md', 'functional-description.md']])
        self.put('old/boundary.md', '# Section 1\n'+''.join('| file | `'+p+'` | own |\n'
                                                        for p in judge['requiredWorkDocuments']))
        self.config['roleDefinitions'] = dict(tickets=definition, leader=built_in, judge=judge)
        check = preflight_role(self.root, self.config)
        self.assertTrue(check['permissionsComplete'], check)
        member = example()
        member['modules'][0]['writeSet'].append('src/unowned.py')
        self.put(definition['member'], json.dumps(member))
        self.assertFalse(preflight_role(self.root, self.config)['permissionsComplete'])

    def test_cross_module_and_invalid_selection(self):
        self.project()
        for update in [{'moduleId': 'unknown'}, {'featureId': 'post'}, {'featureId': None},
                       {'writeSet': ['src/post.py']}, {'moduleId': None}]:
            request = copy.deepcopy(self.init_request())
            request['plan']['nodes'][0].update(update)
            with self.subTest(update=update), self.assertRaises(Rejected):
                operate(self.root, 'case', 'init', request)
        self.config['roles']['tickets']['writeFiles'].append('src/absent.py')
        with self.assertRaisesRegex(Rejected, 'outside member modules'):
            operate(self.root, 'case', 'init', self.init_request())

    def test_core_dependencies_never_grant_writes_or_replace_module_scope(self):
        self.project()
        role = self.config['roles']['tickets']
        member = example()
        member['modules'][0]['features'][0]['coreFiles'] = [
            dict(path='src/save.py', type='entry', symbol='save()', purpose='保存草稿'),
            dict(path='src/post.py', type='dependency', purpose='调用发布状态查询'),
            dict(path='services/shared.py', type='dependency', symbol='can_edit', purpose='只读查询')]
        self.put(role['member'], json.dumps(member))
        self.assertEqual(self.cli('list-members', {})['members'][0]['modules'], member['modules'])
        self.assertNotIn('services/shared.py', boundary_paths(self.root, role['boundary']))
        self.assertEqual(self.cli('check-conflicts', {'member': member})['conflicts'], [])
        self.node['writeSet'] = ['src/post.py']
        with self.assertRaisesRegex(Rejected, 'exceeds module writeSet'):
            operate(self.root, 'case', 'init', self.init_request())
        self.node['writeSet'] = ['src/load.py']
        self.assertIn('schedulerToken', operate(self.root, 'case', 'init', self.init_request()))

    def test_core_file_validation_rejects_malformed_and_unsafe_references(self):
        row = dict(path='src/save.py', type='entry', purpose='保存草稿')
        self.put('src/save.py', 'pass')
        invalid = [None, {}, [], '', [None], [dict(row, extra=True)], [dict(row, symbol='')],
                   [dict(row, type='read')], [dict(row, type=[])], [dict(row, purpose=' ')],
                   [dict(row, purpose='new\nline')], [dict(row, symbol='code|row')],
                   [dict(row, path=[])], [dict(row, path='src/post.py')],
                   [row, dict(row, type='test')], [dict(row, symbol='save'), dict(row, symbol='save')]]
        for path in ['../x', './a', 'src', 'src/', 'src/a*', 'src//save.py', 'src\\save.py', 'C:/a',
                     '.git/config', 'a/.ans/settings', '.env', 'private/.ssh/id', 'docs/scheduling/x.md',
                     '角色卡/tickets/boundary.md']:
            invalid.append([dict(row, type='dependency', path=path)])
        for rows in invalid:
            member = example()
            member['modules'][0]['features'][0]['coreFiles'] = rows
            with self.subTest(rows=rows), self.assertRaises(Rejected):
                self.create(member)
        self.assertFalse((self.root/'角色卡/tickets').exists())

    def test_core_tables_stay_in_sync_across_feature_changes(self):
        member = example()
        rows = [dict(path='src/save.py', type='entry', symbol='save()', purpose='保存输入'),
                dict(path='src/save.py', type='validation', symbol='validate()', purpose='核验字段'),
                dict(path='.github/workflows/smoke.yml', type='dependency', purpose='核对持续集成')]
        member['modules'][0]['features'][0]['coreFiles'] = rows
        created = self.cli('create-member', {'leaderToken': self.token, 'member': member})
        self.assertEqual(created['role']['writeFiles'], ['src/save.py', 'src/load.py', 'src/post.py'])
        folder = self.root/'角色卡/tickets'
        nav = folder/'feature-map.md'
        text = nav.read_text(encoding='utf8')
        self.assertEqual(text.count('[`src/save.py`](../../src/save.py)'), 2)
        self.assertIn('`validate()`', text)
        self.assertIn('只读依赖', text)
        params = dict(roleId='tickets', moduleId='draft')
        self.manage('add-feature', **params, feature=dict(featureId='retry', featureName='重试', coreFiles=rows[:1]))
        self.manage('update-feature', **params, featureId='retry', featureName='重试保存')
        self.assertIn('| 重试保存 | [`src/save.py`]', nav.read_text(encoding='utf8'))
        self.manage('remove-feature', **params, featureId='retry')
        self.assertNotIn('重试保存', nav.read_text(encoding='utf8'))
        self.assertEqual(self.cli('list-members', {})['members'][0]['modules'], member['modules'])
        snapshot = {p: p.read_bytes() for p in folder.rglob('*') if p.is_file()}
        with self.assertRaisesRegex(Rejected, 'outside module writeSet'):
            self.manage('update-module', **params, writeSet=['src/load.py'])
        with self.assertRaises(Rejected):
            self.manage('update-feature', **params, featureId='save', coreFiles=[])
        self.assertEqual(snapshot, {p: p.read_bytes() for p in folder.rglob('*') if p.is_file()})

    def test_core_table_edits_preserve_handwritten_navigation_and_boundary(self):
        self.create()
        folder = self.root/'角色卡/tickets'
        nav = folder/'feature-map.md'
        old = nav.read_text(encoding='utf8').replace('- [保存草稿](docs/feature/draft/save.md) (`save`)',
                '| [保存草稿](../../README.md) `save` | 手写说明。 |')
        nav.write_text(old, encoding='utf8')
        self.put('角色卡/tickets/docs/feature/draft/save.md', '客户说明。')
        row = dict(path='src/save.py', type='implementation', symbol='save()', purpose='第一次保存')
        for purpose in ('第一次保存', '修改后的说明', '修改后的说明'):
            result = self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save',
                                 coreFiles=[dict(row, purpose=purpose)])
            self.assertLessEqual({Path(p).name for p in result['changedFiles']},
                                 {'member.json', 'feature-map.md', 'changelog.md'})
        text = nav.read_text(encoding='utf8')
        self.assertIn('| [保存草稿](../../README.md) `save` | 手写说明。 |', text)
        self.assertEqual(text.count('修改后的说明'), 1)
        self.assertNotIn('第一次保存', text)
        self.assertEqual((folder/'docs/feature/draft/save.md').read_text(encoding='utf8'), '客户说明。')
        custom = '# 手写导航\n\n## 历史参考\n\n[客户补充的操作步骤](operations.md)\n'
        nav.write_text(custom, encoding='utf8')
        for purpose in ('第一次保存', '修改后的说明'):
            self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save',
                        coreFiles=[dict(row, purpose=purpose)])
        text = nav.read_text(encoding='utf8')
        self.assertTrue(text.startswith(custom))
        self.assertIn('**功能点核心文件表** `draft`', text)
        self.assertEqual(text.count('修改后的说明'), 1)
        self.assertNotIn('第一次保存', text)
        self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save',
                    featureName='保存输入', coreFiles=[dict(row, purpose='最新说明')])
        text = nav.read_text(encoding='utf8')
        self.assertIn('[客户补充的操作步骤](operations.md)', text)
        self.assertNotIn('修改后的说明', text)
        self.assertEqual(text.count('最新说明'), 1)

    def test_generated_navigation_preserves_notes_through_combined_feature_edits(self):
        member = example()
        row = dict(path='src/save.py', type='entry', symbol='save()', purpose='旧版保存')
        member['modules'][0]['features'][0].update(coreFiles=[row], description='记录旧数据。',
                                                 flowId='FLOW-SAVE', flow=['输入', '保存'])
        self.create(member)
        folder = self.root/'角色卡/tickets'
        nav = folder/'feature-map.md'
        original = nav.read_text(encoding='utf8')
        old = original.replace('<!-- ANS-CORE-FILES -->', '留存手写备注\n\n<!-- ANS-CORE-FILES -->', 1)
        old = old.replace('- [打开草稿]', '\n两项功能共用草稿。\n\n- [打开草稿]')
        old = old.replace('- `src/load.py`', '- `src/load.py`\n\n写集备注也须保留。')
        nav.write_text(old, encoding='utf8')
        params = dict(roleId='tickets', moduleId='draft')
        self.manage('update-feature', **params, featureId='save', featureName='保存输入',
                    description='记录新数据。', coreFiles=[dict(row, purpose='新版保存')])
        updated = nav.read_text(encoding='utf8')
        self.assertIn('- [保存输入](docs/feature/draft/save.md) (`save`) · `FLOW-SAVE` 记录新数据。', updated)
        self.assertIn('| 保存输入 | [`src/save.py`]', updated)
        self.assertNotIn('旧版保存', updated)
        self.assertNotIn('记录旧数据。', updated)
        self.assertEqual(updated.count('留存手写备注'), 1)
        self.manage('update-module', **params, writeSet=['src/save.py', 'src/load.py', 'src/undo.py'])
        self.manage('add-feature', **params, feature=dict(featureId='undo', featureName='撤销',
                    coreFiles=[dict(row, path='src/undo.py', purpose='撤销输入')]))
        updated = nav.read_text(encoding='utf8')
        self.assertIn('- [撤销](docs/feature/draft/undo.md) (`undo`)', updated)
        self.assertEqual(updated.count('撤销输入'), 1)
        self.assertEqual(updated.count('<!-- ANS-CORE-FILES -->'), 1)
        self.assertIn('留存手写备注', updated)
        self.manage('remove-feature', **params, featureId='undo')
        updated = nav.read_text(encoding='utf8')
        self.assertNotIn('撤销', updated)
        self.assertIn('新版保存', updated)
        self.manage('remove-feature', **params, featureId='save')
        updated = nav.read_text(encoding='utf8')
        for phrase in ['新版保存', 'ANS-CORE-FILES', 'FLOW-SAVE', '保存输入']:
            self.assertNotIn(phrase, updated)
        for phrase in ['留存手写备注', '两项功能共用草稿。', '写集备注也须保留。', '- `src/undo.py`']:
            self.assertEqual(updated.count(phrase), 1)
        self.assertFalse(list(folder.glob('*-feature-map.md')))

    def test_unrecognized_feature_list_keeps_a_full_navigation_snapshot(self):
        self.create()
        folder = self.root/'角色卡/tickets'
        nav = folder/'feature-map.md'
        handwritten = nav.read_text(encoding='utf8').replace('- [保存草稿](docs/feature/draft/save.md) (`save`)',
                                                              '保存步骤改在离线手册中说明。')
        nav.write_text(handwritten, encoding='utf8')
        self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save',
                    featureName='保存输入', coreFiles=[dict(path='src/save.py', type='entry', purpose='保存')])
        backup, = folder.glob('*-feature-map.md')
        self.assertEqual(backup.read_text(encoding='utf8'), handwritten)
        current = nav.read_text(encoding='utf8')
        self.assertIn(backup.name, current)
        self.assertIn('| 保存输入 | [`src/save.py`]', current)

    def test_transferred_core_tables_relocate_module_documents(self):
        member = example()
        draft = member['modules'][0]
        path = '角色卡/tickets/docs/feature/draft/save.md'
        draft['writeSet'].append(path)
        rows = [dict(path=path, type='doc', symbol='# 保存草稿', purpose='核对保存条件'),
                dict(path='src/save.py', type='implementation', purpose='保存输入'),
                dict(path='src/post.py', type='dependency', purpose='查询状态')]
        draft['features'][0]['coreFiles'] = rows
        self.create(member)
        self.create(dict(roleId='qa', roleName='测试', modules=[dict(moduleId='qa', moduleName='回归',
                    writeSet=['tests/test.py'], features=[dict(featureId='run', featureName='执行')])]))
        self.manage('transfer-module', roleId='tickets', moduleId='draft', toRoleId='qa')
        folder = self.root/'角色卡/qa'
        moved = json.loads((folder/'member.json').read_bytes())['modules'][-1]
        dest = path.replace('/tickets/', '/qa/')
        self.assertEqual(moved['features'][0]['coreFiles'], [dict(rows[0], path=dest), *rows[1:]])
        self.assertIn(dest, moved['writeSet'])
        self.assertIn('(docs/feature/draft/save.md)', (folder/'feature-map.md').read_text(encoding='utf8'))
        self.assertNotIn('核对保存条件', (self.root/'角色卡/tickets/feature-map.md').read_text(encoding='utf8'))

    def test_missing_manifest_does_not_fall_back(self):
        self.project()
        role = self.config['roles']['tickets']
        (self.root/role.pop('member')).unlink()
        self.node.pop('moduleId')
        self.node.pop('featureId')
        with self.assertRaisesRegex(Rejected, 'Missing member'):
            operate(self.root, 'case', 'init', self.init_request())

    def brief(self, op, scheduler):
        board = op('whiteboard', schedulerToken=scheduler, problem='Draft is lost', solution='Save draft')
        op('record-briefing', schedulerToken=scheduler, planRevision=1, reference='Team test fixture',
           whiteboardSha256=board['whiteboardSha256'])

    def test_named_member_lifecycle_and_stale_module(self):
        self.project()
        def op(command, **kwargs):
            return operate(self.root, 'case', command, kwargs)
        scheduler = self.cli('init', self.init_request(), task='case')['schedulerToken']
        op('accept-plan', stateRevision=1, planRevision=1, acceptanceToken=self.acceptance,
           criteria=dict(path='criteria.md', version='1', sha256=file_hash(self.root, 'criteria.md'),
                         criterionIds=['c']), customerApproval=dict(source='fixture', reference='test'),
           requiredNodes=['edit'])
        self.brief(op, scheduler)
        a = op('dispatch', nodeId='edit', workerId='agent', schedulerToken=scheduler)['assignment']
        self.assertEqual((a['roleName'], a['moduleName'], a['featureName']), ('工单开发', '草稿', '保存草稿'))
        self.assertIn('member', a['revisions'])
        op('ack', **a)
        op('run-check', **a, checkId='ok')
        op('report', **a, reportId='report', kind='complete', summary='saved', changedPaths=['src/save.py'])
        s = op('status')['state']
        self.assertEqual(s['nodes'][0]['moduleId'], 'draft')
        op('verify', nodeId='edit', attemptId=a['attemptId'], acceptanceToken=self.acceptance,
           stateRevision=s['stateRevision'], candidate=s['nodes'][0]['currentCandidate'],
           criteriaVersion='1', criteriaSha256=file_hash(self.root, 'criteria.md'), verdict='pass',
           summary='ok', criteriaResults=[dict(criterionId='c', verdict='pass',
                                             evidence=[dict(kind='report', reportId='report')])])
        self.assertTrue(op('status')['state']['taskComplete'])
        member = example()
        member['modules'][0]['moduleName'] = '新版草稿'
        self.put('角色卡/tickets/member.json', json.dumps(member))
        self.assertFalse(op('status')['state']['taskComplete'])

    def manage(self, cmd, **data):
        return operate(self.root, None, cmd, dict(leaderToken=self.token, **data))

    def test_staffing_round_trip_and_boundaries(self):
        self.create()
        folder = self.root/'角色卡/tickets'
        for directory in ('feature', 'fix', 'design', 'change'):
            self.assertTrue((folder/'docs'/directory).is_dir())
        self.put('角色卡/tickets/memo.md', 'private notes')
        self.put('角色卡/tickets/docs/feature/draft/save.md', 'original content')
        self.manage('update-member', roleId='tickets', roleName='订单', description='处理订单', group='业务')
        module = dict(moduleId='refund', moduleName='退款', writeSet=['src/return.py'],
                      features=[dict(featureId='apply', featureName='申请退款')])
        self.manage('add-module', roleId='tickets', module=module)
        self.manage('update-module', roleId='tickets', moduleId='refund',
                    moduleName='退款处理', writeSet=['src/refund.py'])
        self.manage('add-feature', roleId='tickets', moduleId='refund',
                    feature={'featureId': 'done', 'featureName': '退款完成'})
        self.manage('update-feature', roleId='tickets', moduleId='refund', featureId='done', featureName='确认退款')
        self.assertIn('确认退款', (folder/'feature-map.md').read_text(encoding='utf8'))
        self.assertIn('退款处理', (folder/'role-card.md').read_text(encoding='utf8'))
        self.assertIn('处理订单', (folder/'functional-description.md').read_text(encoding='utf8'))
        self.assertIn('src/refund.py', (folder/'boundary.yaml').read_text(encoding='utf8'))
        self.assertNotIn('src/return.py', (folder/'boundary.md').read_text(encoding='utf8'))
        self.manage('remove-feature', roleId='tickets', moduleId='refund', featureId='done')
        self.manage('remove-module', roleId='tickets', moduleId='refund')
        self.assertNotIn('src/refund.py', (folder/'boundary.yaml').read_text(encoding='utf8'))
        self.assertTrue((folder/'docs/feature/refund/done.md').exists())
        self.assertEqual((folder/'memo.md').read_text(), 'private notes')
        self.assertEqual((folder/'docs/feature/draft/save.md').read_text(), 'original content')
        self.assertFalse((self.root/'src').exists())
        self.assertEqual(self.cli('list-members', {})['members'][0]['roleName'], '订单')
        self.assertIn('remove-module', (folder/'changelog.md').read_text(encoding='utf8'))

    def test_flow_metadata_survives_edits_and_transfer(self):
        member = example()
        draft = member['modules'][0]
        draft.update(flowId='FLOW-DRAFT', description='暂存内容。', flow=['编辑', '保存'])
        draft['features'][0].update(flowId='FLOW-SAVE', description='保存未提交的工单。',
                                    flow=['填写', '校验', '暂存'])
        self.create(member)
        folder = self.root/'角色卡/tickets'
        doc = folder/'docs/feature/draft/save.md'
        self.assertIn('填写 → 校验 → 暂存', doc.read_text(encoding='utf8'))
        self.manage('update-module', roleId='tickets', moduleId='draft', description='编辑或恢复内容。')
        self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save',
                    description='保存后可继续编辑。', flow=['输入', '写入草稿'])
        self.manage('update-member', roleId='tickets', roleName='工单维护')
        nav = (folder/'feature-map.md').read_text(encoding='utf8')
        self.assertIn('FLOW-DRAFT', nav)
        self.assertIn('编辑或恢复内容。', nav)
        self.assertIn('输入 → 写入草稿', nav)
        self.assertNotIn('保存未提交的工单。', nav)
        self.assertIn('保存后可继续编辑。', doc.read_text(encoding='utf8'))
        self.create(dict(roleId='qa', roleName='测试', modules=[dict(moduleId='qa', moduleName='回归',
                    writeSet=['tests/test.py'], features=[dict(featureId='run', featureName='执行')])]))
        self.manage('transfer-module', roleId='tickets', moduleId='draft', toRoleId='qa')
        data = self.cli('project-map', {'check': True})
        moved = next(r for r in data['members'] if r['roleId']=='qa')['modules'][-1]
        self.assertEqual(moved['flowId'], 'FLOW-DRAFT')
        self.assertEqual(moved['features'][0]['flowId'], 'FLOW-SAVE')
        self.assertEqual(moved['features'][0]['flow'], ['输入', '写入草稿'])
        self.assertEqual(moved['writeSet'], draft['writeSet'])

    def test_flow_metadata_validation_and_uniqueness(self):
        for metadata in [dict(description='没有编号'), dict(flowId='LONE'), dict(flowId='bad id', description='x'),
                         dict(flowId='A', description='x', flow='one'),
                         dict(flowId='A', description='x', flow=['one']),
                         dict(flowId='A', description='x', flow=['one', ''])]:
            member = example()
            member['modules'][0]['features'][0].update(metadata)
            with self.subTest(metadata=metadata), self.assertRaises(Rejected):
                self.create(member)
        self.create()
        self.manage('update-module', roleId='tickets', moduleId='draft', description='暂存内容。', flowId='F1')
        with self.assertRaisesRegex(Rejected, 'Duplicate flowId'):
            self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save',
                        description='保存内容。', flowId='f1')
        other = dict(roleId='qa', roleName='QA', modules=[dict(moduleId='qa', moduleName='回归',
                     writeSet=['tests/test.py'], features=[dict(featureId='run', featureName='运行',
                     description='执行回归。', flowId='F1')])])
        with self.assertRaisesRegex(Rejected, 'Duplicate flowId'):
            self.create(other)
        self.assertFalse((self.root/'角色卡/qa').exists())

    def test_transfer_ownership_archive_and_conflict(self):
        self.create()
        qa = dict(roleId='qa', roleName='QA', modules=[dict(moduleId='test-flow', moduleName='QA',
                  writeSet=['tests/test.py'], features=[dict(featureId='run', featureName='test')])])
        self.create(qa)
        self.put('角色卡/tickets/docs/feature/draft/save.md', 'important')
        self.put('src/save.py', 'unchanged')
        candidate = copy.deepcopy(qa)
        candidate['modules'][0]['writeSet'] = ['src/save.py']
        self.assertEqual(self.cli('check-conflicts', {'member': candidate})['status'], 'conflict')
        with self.assertRaisesRegex(Rejected, 'already owned'):
            self.manage('update-module', roleId='qa', moduleId='test-flow', writeSet=['src/save.py'])
        self.cli('transfer-module', dict(leaderToken=self.token, roleId='tickets', moduleId='draft', toRoleId='qa'))
        for rid, owns in [('tickets', False), ('qa', True)]:
            self.assertEqual('src/save.py' in boundary_paths(self.root, '角色卡/'+rid+'/boundary.md'), owns)
            self.assertEqual((self.root/'角色卡'/rid/'docs/feature/draft/save.md').read_text(), 'important')
        with self.assertRaisesRegex(Rejected, 'one module'):
            self.manage('transfer-module', roleId='tickets', moduleId='publish', toRoleId='qa')
        self.assertFalse(self.cli('check-conflicts', {})['conflicts'])
        self.manage('remove-member', roleId='tickets')
        self.assertTrue((self.root/'角色卡/tickets/archived.json').is_file())
        self.assertEqual([m['roleId'] for m in self.cli('list-members', {})['members']], ['qa'])
        self.assertEqual((self.root/'src/save.py').read_text(), 'unchanged')

    def test_migrated_navigation_keeps_handwritten_feature_rows(self):
        self.create()
        nav = self.root/'角色卡/tickets/feature-map.md'
        original = nav.read_text(encoding='utf8')
        old_line = '- [保存草稿](docs/feature/draft/save.md) (`save`)'
        custom = '| [保存草稿](docs/feature/draft/save.md) `save` | 处理关闭窗口的分支。 |'
        nav.write_text(original.replace(old_line, custom).replace(
            '- [打开草稿](docs/feature/draft/load.md) (`load`)',
            '| [打开草稿](docs/feature/draft/load.md) `load` | 恢复未完成项。 |'), encoding='utf8')
        self.manage('add-feature', roleId='tickets', moduleId='draft',
                    feature={'featureId':'discard', 'featureName':'丢弃草稿'})
        self.assertIn(custom, nav.read_text(encoding='utf8'))
        self.assertIn('丢弃草稿', nav.read_text(encoding='utf8'))
        self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save', featureName='保存')
        self.assertIn(custom.replace('保存草稿','保存'), nav.read_text(encoding='utf8'))
        self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save',
                    description='暂存当前工单。', flowId='FLOW-SAVE', flow=['打开', '暂存'])
        self.manage('update-feature', roleId='tickets', moduleId='draft', featureId='save',
                    description='保存当前工单。')
        updated = nav.read_text(encoding='utf8')
        self.assertEqual(updated.count('FLOW-SAVE'), 1)
        self.assertIn('处理关闭窗口的分支。', updated)
        self.assertIn('保存当前工单。', updated)
        self.assertNotIn('暂存当前工单。', updated)

    def test_batch_write_rollback(self):
        from unittest.mock import patch
        from coordination_store import atomic
        self.create()
        before = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        def broken(path, value):
            if path.name == 'member.json':
                raise OSError('disk full')
            atomic(path, value)
        with patch('personnel.atomic', side_effect=broken), self.assertRaisesRegex(OSError, 'disk full'):
            self.manage('remove-module', roleId='tickets', moduleId='publish')
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

    def test_leader_files_and_source_denial(self):
        self.create()
        self.cli('write-leader-file', {'leaderToken':'invalid', 'path':'docs/read.md', 'content':'x'}, 2)
        for path in ('README.md', '.gitignore', 'docs/architecture.md', '角色卡/tickets/docs/design/a.md'):
            self.manage('write-leader-file', path=path, content='hello')
            self.assertEqual((self.root/path).read_text(), 'hello')
        self.manage('update-config', settings={'maxConcurrentWorkers': 2, 'sourceRoots':['lib']})
        for path in ['src/a.py','src/info.md','scripts/team.py','scripts/notes.md','tests/a.py',
                     'docs/../src/a.py','docs/src/x.md','docs/tasks.js','docs/build.ps1','docs/acceptance/pass.md',
                     '.ans/runtime/fake.json','.ans/leader.json','角色卡/tickets/boundary.md',
                     '角色卡/tickets/member.json','角色卡/tickets/docs/fake.ts','lib/a.md','docs/scheduling/abc.md']:
            with self.subTest(path=path), self.assertRaises(Rejected):
                self.manage('write-leader-file', path=path, content='forbidden')
        for settings in [{'sourceRoots':[]}, {'roles':{}}, {'checks':{}}, {'maxConcurrentWorkers':False},
                         {'schedulerRoleId':'other'}, {'acceptanceAuthority':{}}]:
            with self.assertRaises(Rejected):
                self.manage('update-config', settings=settings)
        config = json.loads((self.root/'.ans/project.json').read_text())
        self.assertEqual(config['maxConcurrentWorkers'], 2)
        config['roles']['leader'] = {'writeFiles':['src/a.py']}
        with self.assertRaises(Rejected):
            self.manage('write-leader-file', path='.ans/project.json', content=json.dumps(config))
        self.assertFalse((self.root/'src').exists())

    def test_config_identity_and_active_task_protection(self):
        self.project()
        request = self.init_request()
        for rid in ('leader', 'LEADER', 'custom-scheduler'):
            cfg = copy.deepcopy(self.config)
            cfg['schedulerRoleId'] = 'custom-scheduler'
            cfg['roles'][rid] = cfg['roles'].pop('tickets')
            from task_ops import roles_valid
            with self.assertRaisesRegex(Rejected, 'Leader cannot'):
                roles_valid(self.root, cfg)
            self.assertFalse(preflight_role(self.root, cfg)['permissionsComplete'])
        def op(cmd, **kwargs):
            return operate(self.root, 'case', cmd, kwargs)
        scheduler = op('init', **request)['schedulerToken']
        op('accept-plan', stateRevision=1, planRevision=1, acceptanceToken=self.acceptance,
           criteria=dict(path='criteria.md', version='1', sha256=file_hash(self.root, 'criteria.md'),
                         criterionIds=['c']), customerApproval=dict(source='fixture', reference='test'),
           requiredNodes=['edit'])
        self.brief(op, scheduler)
        with self.assertRaisesRegex(Rejected, 'Leader cannot'):
            op('dispatch', nodeId='edit', workerId='leader', schedulerToken=scheduler)
        assignment = op('dispatch', nodeId='edit', workerId='agent', schedulerToken=scheduler)['assignment']
        for cmd, data in [('update-config',dict(settings={'maxConcurrentWorkers': 2})),
                          ('remove-member',dict(roleId='tickets')),
                          ('update-module',dict(roleId='tickets',moduleId='draft',writeSet=['src/x.py']))]:
            with self.assertRaisesRegex(Rejected, 'Active assignment'):
                self.manage(cmd, **data)
        op('stop', **assignment, summary='stopped')
        self.manage('update-member', roleId='tickets', roleName='新名称')
        self.manage('update-module', roleId='tickets', moduleId='draft', writeSet=['src/save.py','src/x.py'])
        role = json.loads((self.root/'.ans/project.json').read_text(encoding='utf8'))['roles']['tickets']
        self.assertEqual(role['roleName'], '新名称')
        self.assertEqual(role['writeFiles'], ['src/save.py','src/post.py'])
        self.assertFalse((self.root/'src/x.py').exists())
