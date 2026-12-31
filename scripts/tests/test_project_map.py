"""Exercise the public project-map CLI and the checked-in feature tables."""
import ast
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import webbrowser

CLI = Path(__file__).resolve().parents[1]/'task_ops.py'
sys.path.insert(0, str(CLI.parent))
from coordination_store import Rejected
from task_ops import operate
import team


class RepositoryCoreFilesTests(unittest.TestCase):
    def test_repository_feature_tables_and_reverse_index_match_the_files(self):
        root = CLI.parents[1]
        report = operate(root, None, 'project-map', {'check':True})
        self.assertEqual(report['status'], 'ok', [i for i in report['issues'] if i['severity'] == 'error'])
        manifests = {p.relative_to(root).as_posix() for p in (root/'角色卡').glob('*/member.json')
                     if not p.with_name('archived.json').exists()}
        self.assertTrue(manifests)
        self.assertEqual({row.get('manifest') for row in report['members']}, manifests)
        self.assertEqual(report['summary']['coveredFeatures'], report['summary']['features'])
        expected = []
        symbols = {}
        for row in report['members']:
            manifest = root/row['manifest']
            source = json.loads(manifest.read_bytes())
            nav = (root/row['navigation']).read_text(encoding='utf-8')
            self.assertEqual(nav.count('<!-- ANS-CORE-FILES -->'), len(source['modules']))
            prefix = manifest.parent.relative_to(root).as_posix()
            modules = {m['moduleId']:m for m in row['modules']}
            for module in source['modules']:
                mid = module['moduleId']
                self.assertIn(team.core_table(module, prefix), nav, f'Outdated navigation: {prefix}/{mid}')
                features = {f['featureId']:f for f in modules[mid]['features']}
                for feature in module['features']:
                    fid = feature['featureId']
                    with self.subTest(role=row['roleId'], module=mid, feature=fid):
                        self.assertTrue(feature.get('coreFiles'))
                        self.assertEqual(features[fid]['coreFiles'], feature['coreFiles'])
                        location = dict(roleId=row['roleId'], moduleId=mid, featureId=fid)
                        if 'flowId' in feature:
                            location['flowId'] = feature['flowId']
                        for item in feature['coreFiles']:
                            path = item['path']
                            self.assertTrue((root/path).is_file(), path)
                            expected.append(location | item)
                            if 'symbol' in item:
                                if path not in symbols:
                                    symbols[path] = self.locations(root/path)
                                self.assertIn(item['symbol'], symbols[path], f"{path} lacks {item['symbol']}")
        actual = [dict(ref, path=f['path']) for f in report['files'] for ref in f['features']]
        self.assertCountEqual(actual, expected)
        self.assertEqual(report['summary']['coreRefs'], len(expected))
        self.assertEqual(report['summary']['coreFiles'], len({entry['path'] for entry in expected}))

    @staticmethod
    def locations(path):
        # Only this repository test reads source. The public CLI never reads arbitrary project code.
        text = path.read_text(encoding='utf-8-sig')
        if path.suffix != '.py':
            return text
        tree = ast.parse(text, filename=str(path))
        definitions = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
        names = {node.name for node in ast.walk(tree) if isinstance(node, definitions)}
        for cls in (node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)):
            names.update(f'{cls.name}.{node.name}' for node in cls.body if isinstance(node, definitions))
        return names


class ProjectMapTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.page = self.root/'docs/project-map.html'

    def put(self, path, text):
        target = self.root/path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding='utf-8')
        return target

    def run_cli(self, *flags, request=None, code=0, command='project-map'):
        proc = subprocess.run([sys.executable, '-B', str(CLI), '--root', str(self.root),
                               command, *flags, '--request', '-'],
                              input=json.dumps(request or {}), capture_output=True, encoding='utf-8')
        self.assertEqual(code, proc.returncode, proc.stderr+proc.stdout[:400])
        return json.loads(proc.stdout)

    def member(self, prefix='角色卡/api', rid='api', path='src/save.py'):
        self.put(prefix+'/role-card.md', '# 订单开发\n\n角色 ID (roleId)：`'+rid+'`\n<!-- ANS-MEMBER-V1 -->')
        self.put(prefix+'/boundary.md', '## Section 1\n| file | `'+path+'` | owner |\n')
        self.put(prefix+'/feature-map.md', '## 草稿 `draft`\n| [保存订单](../../'+path+') `save` | 仅保存。 |')
        self.put(prefix+'/member.json', json.dumps({
            'roleId':rid, 'roleName':'订单开发', 'group':'项目组',
            'modules':[dict(moduleId='draft', moduleName='草稿', writeSet=[path],
                            features=[dict(featureId='save', featureName='保存订单', coreFiles=[
                                dict(path=path, type='entry', purpose='保存订单草稿', symbol='save')])])]}))
        return prefix

    def test_read_only_json_and_idempotent_self_contained_page(self):
        self.member()
        self.put('src/save.py', 'never-include-file-body')
        self.put('src/.env', 'never-include-config')
        data = self.run_cli('--check')
        self.assertFalse(self.page.exists())
        self.assertFalse((self.root/'.ans').exists())
        self.assertEqual(data['issues'], [])
        feature = data['members'][0]['modules'][0]['features'][0]
        self.assertEqual(feature['entry'], 'src/save.py')
        self.assertEqual(data['files'][0]['owners'], [dict(roleId='api', moduleId='draft')])
        self.assertEqual(self.run_cli()['map'], 'docs/project-map.html')
        page = self.page.read_text(encoding='utf-8')
        raw = re.search(r'<script id="data" type="application/json">(.*?)</script>', page)[1]
        self.assertEqual(json.loads(raw), data)
        self.assertNotIn('never-include', page)
        self.assertNotIn('src/.env', page)
        self.assertNotIn('<script src=', page)
        previous = self.page.stat().st_mtime_ns
        self.run_cli()
        self.assertEqual(previous, self.page.stat().st_mtime_ns)
        self.assertFalse((self.root/'.ans').exists())

    def test_reverse_index_tracks_symbols_and_features_without_changing_owners(self):
        manifest = self.root/self.member()/'member.json'
        member = json.loads(manifest.read_bytes())
        draft = member['modules'][0]
        save = draft['features'][0]
        save.update(description='暂存订单', flowId='FLOW-SAVE')
        save['coreFiles'].append(dict(path='src/save.py', type='validation', symbol='check', purpose='检查数量'))
        draft['features'].append(dict(featureId='review', featureName='复核订单', coreFiles=[
            dict(path='src/save.py', type='implementation', symbol='check', purpose='复用数量校验')]))
        manifest.write_text(json.dumps(member), encoding='utf-8')
        self.member('角色卡/reader', 'reader', 'src/read.py')
        reader = self.root/'角色卡/reader/member.json'
        other = json.loads(reader.read_bytes())
        other['modules'][0]['features'][0]['coreFiles'].append(
            dict(path='src/save.py', type='dependency', symbol='save', purpose='读取已保存的草稿'))
        reader.write_text(json.dumps(other), encoding='utf-8')
        self.put('src/save.py', 'do-not-parse-source')
        self.put('src/read.py', 'abc')
        data = self.run_cli('--check')
        self.assertNotIn('do-not-parse-source', json.dumps(data))
        self.assertFalse(self.page.exists())
        self.assertEqual(data['summary']['errors'], 0)
        self.assertEqual(data['summary']['files'], 2)
        self.assertEqual(data['summary']['coreFiles'], 2)
        self.assertEqual(data['summary']['coreRefs'], 5)
        self.assertEqual(data['summary']['coveredFeatures'], 3)
        file = next(f for f in data['files'] if f['path'] == 'src/save.py')
        self.assertEqual(file['owners'], [dict(roleId='api', moduleId='draft')])
        self.assertCountEqual([(r['roleId'],r['featureId'],r['symbol'],r['type']) for r in file['features']], [
            ('api','save','save','entry'), ('api','save','check','validation'),
            ('api','review','check','implementation'), ('reader','save','save','dependency')])
        entry, = [r for r in file['features'] if r['type'] == 'entry']
        self.assertEqual(entry, dict(roleId='api', moduleId='draft', featureId='save', flowId='FLOW-SAVE',
                                     type='entry', symbol='save', purpose='保存订单草稿'))
        owner = next(m for m in data['members'] if m['roleId'] == 'reader')
        self.assertEqual(owner['modules'][0]['writeSet'], ['src/read.py'])

    def test_unowned_dependency_outside_scan_roots_and_missing_files_trace_back_to_features(self):
        manifest = self.root/self.member()/'member.json'
        data = json.loads(manifest.read_bytes())
        feature = data['modules'][0]['features'][0]
        feature['coreFiles'].extend([
            dict(path='src/save.py', type='validation', symbol='check', purpose='检查数量'),
            dict(path='shared/tax.md', type='dependency', purpose='税率说明')])
        manifest.write_text(json.dumps(data), encoding='utf-8')
        self.put('shared/tax.md', 'never-read-document-body')
        result = self.run_cli('--check')
        self.assertEqual(result['summary']['files'], 1)
        self.assertEqual(result['summary']['coreFiles'], 2)
        self.assertEqual(result['summary']['missing'], 1)
        self.assertEqual(result['summary']['unowned'], 1)
        locations = [dict(roleId='api', moduleId='draft', featureId='save')]
        missing, = [i for i in result['issues'] if i['code'] == 'missing-file']
        self.assertEqual(missing['features'], locations)  # one feature, two symbols
        warning, = [i for i in result['issues'] if i['code'] == 'unowned-file']
        self.assertEqual(warning['features'], locations)
        self.assertEqual(warning['path'], 'shared/tax.md')
        file = next(f for f in result['files'] if f['path'] == 'shared/tax.md')
        self.assertTrue(file['exists'])
        self.assertEqual(file['owners'], [])
        self.assertNotIn('never-read-document-body', json.dumps(result))

    def test_errors_are_local_to_the_row_and_untrusted_metadata_is_not_published(self):
        manifest = self.root/self.member()/'member.json'
        data = json.loads(manifest.read_bytes())
        features = data['modules'][0]['features']
        save = features[0]
        save.update(description='暂存订单', flowId='FLOW-SAVE')
        item, = save['coreFiles']
        save['coreFiles'].extend([
            dict(item), dict(item, path='other/file.py'), dict(item, symbol=''),
            dict(item, path='../hidden.py', type='dependency'),
            dict(item, path='.ans/private.json', type='dependency'),
            dict(item, token='never-include-secret'), None,
            dict(item, path='src/.env', type='dependency'),
            dict(item, symbol='check', type='validation')])
        features.append(dict(featureId='history', featureName='订单历史', coreFiles=[
            dict(path='src/save.py', type='implementation', purpose='读取历史')]))
        self.put('src/save.py', 'abc')
        manifest.write_text(json.dumps(data), encoding='utf-8')
        before = manifest.read_bytes()
        result = self.run_cli('--check', code=1)
        self.assertEqual(before, manifest.read_bytes())
        self.assertFalse(self.page.exists())
        self.assertEqual(result['summary']['coveredFeatures'], 1)
        self.assertEqual(result['summary']['coreRefs'], 3)
        self.assertEqual(result['summary']['features'], 2)
        errors = [i for i in result['issues'] if i['severity'] == 'error']
        self.assertEqual({i['coreRow']: i['code'] for i in errors}, {
            2:'duplicate-core-file', 3:'outside-core-write-set', 4:'invalid-core-file',
            5:'unsafe-core-file', 6:'unsafe-core-file', 7:'invalid-core-file', 8:'invalid-core-file',
            9:'unsafe-core-file'})
        for issue in errors:
            self.assertEqual((issue['roleId'],issue['moduleId'],issue['featureId'],issue['flowId']),
                             ('api','draft','save','FLOW-SAVE'))
        good = result['members'][0]['modules'][0]['features'][0]
        self.assertTrue(good['coreFilesInvalid'])
        self.assertEqual([r['symbol'] for r in good['coreFiles']], ['save','check'])
        self.assertEqual(len(result['files']), 1)
        self.assertEqual(len(result['files'][0]['features']), 3)
        self.run_cli(code=1)
        for unpublished in ['../hidden.py', '.ans/private.json', 'never-include-secret', 'src/.env']:
            self.assertNotIn(unpublished, json.dumps(result))
            self.assertNotIn(unpublished, self.page.read_text(encoding='utf-8'))
        self.run_cli(command='list-members', code=2)

    def test_absent_table_is_legacy_but_empty_or_malformed_table_fails_audit(self):
        manifest = self.root/self.member()/'member.json'
        member = json.loads(manifest.read_bytes())
        feature = member['modules'][0]['features'][0]
        feature.pop('coreFiles')
        self.put('src/save.py', 'abc')
        manifest.write_text(json.dumps(member), encoding='utf-8')
        result = self.run_cli('--check')
        warning, = result['issues']
        self.assertEqual((warning['severity'],warning['code'],warning['featureId']),
                         ('warning','missing-core-files','save'))
        self.assertEqual(result['files'][0]['features'], [])
        self.assertEqual(result['summary']['coveredFeatures'], 0)
        self.run_cli(command='list-members')
        for value in (None, [], {'path':'src/save.py'}, 'src/save.py'):
            with self.subTest(value=value):
                feature['coreFiles'] = value
                manifest.write_text(json.dumps(member), encoding='utf-8')
                result = self.run_cli('--check', code=1)
                issue, = result['issues']
                self.assertEqual(issue['code'], 'invalid-core-files')
                self.assertEqual(issue['featureId'], 'save')
                self.assertEqual(result['summary']['coreFiles'], 0)
                self.assertEqual(result['members'][0]['modules'][0]['features'][0]['coreFiles'], [])
                self.assertEqual(result['files'][0]['owners'], [dict(roleId='api', moduleId='draft')])

    def test_foreign_file_and_output_parameters_never_overwritten(self):
        self.put('docs/project-map.html','handwritten')
        self.run_cli(code=2)
        self.assertEqual(self.page.read_text(), 'handwritten')
        self.run_cli(request={'output':'src/a.py'}, code=2)
        self.assertFalse((self.root/'src').exists())
        self.assertEqual(self.run_cli('--check')['issues'][0]['code'], 'empty-roster')
        self.run_cli('--check', command='list-members', code=2)

    def test_open_refreshes_before_launch_and_encodes_only_the_local_map(self):
        self.root = self.root/'地图 #1 %'
        self.page = self.root/'docs/project-map.html'
        self.member()
        self.put('src/save.py', 'abc')
        self.run_cli()
        self.put('app/new.py', 'abc')
        url = self.page.resolve().as_uri()

        def launch(target):
            self.assertEqual(target, url)
            self.assertIn('app/new.py', self.page.read_text(encoding='utf-8'))
            return True

        with patch('webbrowser.open_new_tab', side_effect=launch) as browser:
            result = operate(self.root, None, 'open-project-map', {'sourceRoots':['app']})
            browser.assert_called_once_with(url)
        self.assertTrue(result['opened'])
        self.assertEqual(result['url'], url)
        self.assertEqual(result['status'], 'ok')
        self.assertFalse((self.root/'.ans').exists())

    def test_open_rejects_other_targets_and_preserves_generation_and_check_modes(self):
        with patch('webbrowser.open_new_tab') as browser:
            for request in ({'check':True}, {'url':'https://example.com'}, {'output':'other.html'}):
                with self.assertRaises(Rejected):
                    operate(self.root, None, 'open-project-map', request)
            self.assertFalse(self.page.exists())
            operate(self.root, None, 'project-map', {'check':True})
            operate(self.root, None, 'project-map', {})
            self.put('docs/project-map.html', 'handwritten')
            with self.assertRaises(Rejected):
                operate(self.root, None, 'open-project-map', {})
            browser.assert_not_called()
        self.assertEqual(self.page.read_text(), 'handwritten')
        self.run_cli('--check', command='open-project-map', code=2)

    def test_open_retains_report_on_browser_failure_and_exposes_audit_errors(self):
        self.member()
        for failure in (False, OSError('no desktop'), webbrowser.Error('no browser')):
            with self.subTest(failure=failure), patch('webbrowser.open_new_tab', side_effect=[failure]):
                result = operate(self.root, None, 'open-project-map', {})
                self.assertEqual(result['status'], 'open-failed')
                self.assertFalse(result['opened'])
                self.assertTrue(self.page.is_file())
                self.assertEqual(result['url'], self.page.resolve().as_uri())
        self.put('角色卡/api/member.json', '{invalid')
        for opened in (True, False):
            with patch('webbrowser.open_new_tab', return_value=opened) as browser:
                result = operate(self.root, None, 'open-project-map', {})
                browser.assert_called_once_with(self.page.resolve().as_uri())
                self.assertEqual(result['status'], 'audit-failed')
                self.assertEqual(result['opened'], opened)

    def test_generated_cards_and_archived_member(self):
        token = self.run_cli(command='init-team')['leaderToken']
        member = dict(roleId='api', roleName='订单', modules=[
            dict(moduleId='draft', moduleName='草稿', writeSet=['src/a.py'],
                 features=[dict(featureId='save', featureName='保存')])])
        self.run_cli(command='create-member', request=dict(member=member, leaderToken=token))
        data = self.run_cli('--check')
        self.assertEqual(data['summary']['missing'], 1)
        self.assertEqual(data['members'][0]['modules'][0]['features'][0]['entry'],
                         '角色卡/api/docs/feature/draft/save.md')
        self.assertNotIn(token, json.dumps(data))
        self.run_cli(command='remove-member', request=dict(roleId='api', leaderToken=token))
        self.assertEqual(self.run_cli('--check')['members'], [])

    def test_registry_legacy_source_coverage_and_no_secrets(self):
        self.put('role-cards/old/role-card.md', '# Existing')
        self.put('role-cards/old/boundary.md', '## Section 1\n| file | `src/common/old/` | old |')
        self.member('other/custom', 'qa', 'engine/a.py')
        self.put('engine/a.py', 'abc')
        self.put('engine/spare.py', 'no owner')
        self.put('engine/node_modules/ignore.js', 'abc')
        self.put('lib/spare.js', 'abc')
        self.put('.ans/project.json', json.dumps(dict(schedulerRoleId='manager', sourceRoots=['engine'],
            roleDefinitions={'manager':{'kind':'built-in'}},roles={'qa':dict(card='other/custom/role-card.md',
            boundary='other/custom/boundary.md',writeFiles=['engine/a.py'],checks={'private':'DO-NOT-LEAK'})})))
        data = self.run_cli('--check', request={'sourceRoots':['lib']})
        self.assertEqual(data['leader']['roleId'], 'manager')
        self.assertEqual(data['summary']['members'], 2)
        self.assertEqual(data['summary']['unowned'], 2)
        self.assertTrue(any(m['legacy'] for m in data['members']))
        self.assertEqual({i['code'] for i in data['issues']}, {'unowned-file','legacy-card','missing-navigation'})
        self.assertNotIn('DO-NOT-LEAK', json.dumps(data))

    def test_broken_member_and_orphan_do_not_hide_valid_work(self):
        self.member()
        self.put('src/save.py', 'abc')
        self.put('角色卡/broken/role-card.md','# Broken')
        self.put('角色卡/broken/member.json','{invalid')
        self.put('角色卡/orphan/member.json','{}')
        self.put('角色卡/missing/role-card.md','# Missing\n<!-- ANS-MEMBER-V1 -->')
        result = self.run_cli('--check',code=1)
        self.assertEqual(result['summary']['features'], 1)
        self.assertEqual(sum(i['code']=='invalid-manifest' for i in result['issues']), 2)
        self.assertIn('invalid-card', {i['code'] for i in result['issues']})
        self.assertEqual(self.run_cli(code=1)['status'],'audit-failed')
        self.assertTrue(self.page.is_file())
        self.run_cli(command='list-members',code=2)  # execution still fails closed

    def test_boundary_and_duplicate_claims_report_both_owners(self):
        self.member()
        self.member('role-cards/b','b')
        self.put('role-cards/b/boundary.md','## Section 1\n')
        self.put('src/save.py','abc')
        data = self.run_cli('--check',code=1)
        self.assertEqual({i['code'] for i in data['issues']},{'outside-boundary','duplicate-owner'})
        self.assertEqual(len(data['files'][0]['owners']), 2)
        self.assertEqual(data['summary']['files'], 1)

    def test_invalid_module_writes_do_not_hide_sibling_modules_or_grant_permissions(self):
        manifest = self.root/self.member()/'member.json'
        self.put('src/save.py', 'abc')
        original = json.loads(manifest.read_text(encoding='utf-8'))
        draft = original['modules'][0]
        for patch in ({}, {'writeSet': []}, {'writeSet': 'src/save.py'},
                      {'writeSet': ['../private.md']}, {'writeSet': ['src/x.py', 'src/x.py']}):
            with self.subTest(patch=patch):
                broken = dict(moduleId='post', moduleName='发布', features=draft['features'], **patch)
                manifest.write_text(json.dumps({**original, 'modules': [draft, broken]}), encoding='utf-8')
                data = self.run_cli('--check', code=1)
                issue, = [i for i in data['issues'] if i['code'] == 'invalid-write-set']
                self.assertEqual((issue['roleId'], issue['moduleId']), ('api', 'post'))
                modules = data['members'][0]['modules']
                self.assertEqual([m['writeSet'] for m in modules], [['src/save.py'], []])
                self.assertEqual(data['summary']['files'], 1)
                self.assertEqual(data['files'][0]['owners'], [dict(roleId='api', moduleId='draft')])
                self.assertNotIn('../private.md', json.dumps(data))
                self.run_cli(command='list-members', code=2)

    def test_two_modules_of_same_member_cannot_share_a_write_path(self):
        manifest = self.root/self.member()/'member.json'
        self.put('src/save.py', 'abc')
        member = json.loads(manifest.read_text(encoding='utf-8'))
        member['modules'].append({**member['modules'][0], 'moduleId': 'post', 'moduleName': '发布'})
        manifest.write_text(json.dumps(member), encoding='utf-8')
        data = self.run_cli('--check', code=1)
        conflict, = [i for i in data['issues'] if i['code'] == 'duplicate-owner']
        self.assertEqual(conflict['path'], 'src/save.py')
        self.assertEqual(conflict['owners'], [dict(roleId='api', moduleId=m) for m in ('draft','post')])
        self.assertEqual(data['summary']['modules'], 2)
        self.assertEqual(data['summary']['files'], 1)
        self.run_cli(command='list-members', code=2)

    def test_flow_ids_link_to_the_correct_module_and_feature_in_audit(self):
        manifest = self.root/self.member()/'member.json'
        member = json.loads(manifest.read_text(encoding='utf-8'))
        module = member['modules'][0]
        module.update(description='维护草稿。', flowId='FLOW-DRAFT', flow=['编辑', '暂存'])
        feature = module['features'][0]
        feature.update(description='保存内容。', flowId='FLOW-SAVE', flow=['检查', '保存'])
        manifest.write_text(json.dumps(member), encoding='utf-8')
        self.put('src/save.py', 'abc')
        data = self.run_cli('--check')
        mapped = data['members'][0]['modules'][0]
        self.assertEqual(mapped['description'], module['description'])
        self.assertEqual(mapped['features'][0], dict(feature, entry='src/save.py'))
        feature['flowId'] = 'flow-draft'
        manifest.write_text(json.dumps(member), encoding='utf-8')
        issue, = self.run_cli('--check', code=1)['issues']
        self.assertEqual(issue['code'], 'duplicate-flow')
        self.assertEqual(issue['flowId'], 'FLOW-DRAFT')
        self.assertEqual(issue['owners'], [dict(roleId='api', moduleId='draft'),
                                          dict(roleId='api', moduleId='draft', featureId='save')])

    def test_errors_and_untrusted_strings_never_escape_page(self):
        self.put('角色卡/old/role-card.md','# </script><script>unsafe()</script>')
        self.put('角色卡/old/boundary.md','## Section 1')
        data = self.run_cli(request={'sourceRoots':['../private','.ans']},code=1)
        self.assertEqual(data['summary']['errors'],2)
        page = self.page.read_text(encoding='utf8')
        self.assertNotIn('<script>unsafe()',page)
        self.assertIn(r'\u003c/script>',page)

    def test_bad_bindings_and_private_scan_paths(self):
        self.member()
        self.put('src/save.py','abc')
        self.put('.ans/project.json',json.dumps({'roles':{'api':dict(
            card='角色卡/api/role-card.md',boundary='角色卡/api/boundary.md',writeFiles=['src/extra.py'])}}))
        self.put('角色卡/api/feature-map.md','## 草稿 `draft`\n- [保存订单](../../.ans/project.json) (`save`)')
        result = self.run_cli('--check',code=1)
        self.assertEqual({i['code'] for i in result['issues']},{'outside-modules','unsafe-entry'})
        self.assertNotIn('entry',result['members'][0]['modules'][0]['features'][0])
        self.put('.ans/project.json','{"roles":[]}')
        self.assertIn('invalid-configuration',{i['code'] for i in self.run_cli('--check',code=1)['issues']})
