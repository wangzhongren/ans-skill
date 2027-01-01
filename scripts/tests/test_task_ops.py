from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).parents[1]))
from coordination_store import Store, Rejected, encoded, file_hash, sha
from task_ops import operate, roles_valid, preflight_role, environment


@contextmanager
def linked_path(link, target, *, directory=False):
    """Prefer real symlinks. Without Windows symlink rights use an NTFS junction."""
    try:
        link.symlink_to(target, target_is_directory=directory)
    except OSError as exc:
        if os.name != 'nt' or exc.winerror != 1314:
            raise
        import _winapi
        # A junction can only target a directory. For a forbidden file leaf place
        # the reparse point at the exact leaf so rejection must precede file I/O.
        _winapi.CreateJunction(str(target if directory else target.parent), str(link))
        directory = True
    try:
        yield
    finally:
        if directory and os.name == 'nt':
            link.rmdir()
        else:
            link.unlink()


def probe(root, folder, message):
    """The child must find its input in the project cwd using only the given PATH."""
    folder.mkdir(parents=True, exist_ok=True)
    (root/'input.txt').write_text(message+'\n', encoding='ascii')
    if os.name == 'nt':
        program = folder/'probe.exe'
        shutil.copyfile(Path(os.environ['SystemRoot'])/'System32/findstr.exe', program)
        return program, ['probe', '/X', message, 'input.txt']
    program = folder/'probe'
    program.write_text('#!/bin/sh\nread -r line < input.txt && printf "%s\\n" "$line"\n', encoding='ascii')
    program.chmod(0o755)
    return program, ['probe']


def select_probe(root, program):
    # Preserve the leaf symlink check on POSIX. A junction selects the directory
    # containing the executable on Windows, including accounts without symlink rights.
    if os.name == 'nt':
        return linked_path(root/'bin', program.parent, directory=True)
    (root/'bin').mkdir(exist_ok=True)
    return linked_path(root/'bin'/program.name, program)


def windows_dacl(path):
    """Read the Windows DACL using SIDs rather than localized account names."""
    import ctypes as ct
    api = ct.WinDLL('advapi32', use_last_error=True)
    descriptor = ct.c_void_p()
    status = api.GetNamedSecurityInfoW(str(path), 1, 4, None, None, None, None, ct.byref(descriptor))
    if status:
        raise ct.WinError(status)
    sddl = ct.c_wchar_p()
    try:
        if not api.ConvertSecurityDescriptorToStringSecurityDescriptorW(descriptor, 1, 4, ct.byref(sddl), None):
            raise ct.WinError(ct.get_last_error())
        return sddl.value
    finally:
        ct.windll.kernel32.LocalFree(sddl)
        ct.windll.kernel32.LocalFree(descriptor)


class TaskOpsTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name).resolve();self.task='case'
  self.put('docs/requirements.md','R1');self.put('docs/design.md','D1');self.put('src/a.py','value=1');self.put('src/b.py','value=2')
  roles={}
  for r in ['a','b']:
   self.put('role-cards/'+r+'/role-card.md','# '+r)
   self.put('role-cards/'+r+'/boundary.md','# Section 1\n| file | `src/'+r+'.py` | owner |')
   roles[r]={'card':'role-cards/'+r+'/role-card.md','boundary':'role-cards/'+r+'/boundary.md','writeFiles':['src/'+r+'.py'],'operations':['implement'],'autoDispatch':True,'checks':{'ok':{'argv':[sys.executable,'-c','assert True']}}}
  self.acceptance='isolated-test-acceptance-secret-'+'a'*32
  self.put('role-cards/acceptance/role-card.md','# independent acceptance')
  self.put('role-cards/acceptance/boundary.md','# Section 1\n| file | `docs/criteria.md` | criteria |')
  self.put('docs/criteria.md','C1: current candidate and real check pass')
  roles['b']['purpose']='independent-test'
  self.config={'schemaVersion':1,'roles':roles,'designFiles':['docs/design.md'],'allowDesignRevision':True}
  self.plan={'schemaVersion':1,'taskId':self.task,'requirement':{'path':'docs/requirements.md','version':'R1'},'design':{'path':'docs/design.md','version':'D1'},'nodes':[{'nodeId':r,'roleId':r,'stage':'implementation','operation':'implement','writeSet':['src/'+r+'.py'],'checks':['ok'],'dependsOn':[] if r=='a' else ['a']} for r in ['a','b']]}
  self.initialize()
 def put(self,path,value):
  p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(value,encoding='utf-8');return p
 def initialize(self, accept=True):
  self.config['acceptanceAuthority']={'roleId':'acceptance','card':'role-cards/acceptance/role-card.md','boundary':'role-cards/acceptance/boundary.md','cardSha256':file_hash(self.root,'role-cards/acceptance/role-card.md'),'boundarySha256':file_hash(self.root,'role-cards/acceptance/boundary.md'),'credentialHash':sha(self.acceptance.encode()),'criteriaFiles':['docs/criteria.md']}
  self.plan['nodes'][1]['readSet']=self.plan['nodes'][0]['writeSet']+self.plan['nodes'][0].get('readSet',[])
  self.put('.ans/project.json',json.dumps(self.config))
  self.request={'configPath':'.ans/project.json','approvedConfigSha256':file_hash(self.root,'.ans/project.json'),'plan':self.plan}
  self.scheduler=self.op('init',self.request)['schedulerToken']
  if accept:self.accept_plan()
 def op(self,command,request=None):
  request=dict(request or {})
  if command in {'dispatch','revise','recover','agent-status','expire-agent','cancel-queue'}:request['schedulerToken']=self.scheduler
  if command in {'accept-plan','verify'}:request['acceptanceToken']=self.acceptance
  if command == 'verify':
   state=self.state(request['nodeId']);approval=self.op('status')['state']['planAcceptance']
   request={'stateRevision':self.op('status')['state']['stateRevision'],'attemptId':state['attemptId'],'candidate':state['currentCandidate'],'criteriaVersion':approval['criteria']['version'],'criteriaSha256':approval['criteria']['sha256'],'verdict':'pass','summary':'independent stage acceptance','criteriaResults':[{'criterionId':'C1','verdict':'pass','evidence':[{'kind':'report','reportId':state.get('latestReport',{}).get('reportId')}]}],**request}
  return operate(self.root,self.task,command,request)
 def brief(self):
  version=self.op('status')['state']['planRevision']
  board=self.op('whiteboard',{'schedulerToken':self.scheduler,'problem':'Fixture output needs updating','solution':'Update A and test B'})
  return self.op('record-briefing',{'schedulerToken':self.scheduler,'planRevision':version,'whiteboardSha256':board['whiteboardSha256'],'reference':'Isolated walkthrough fixture'})
 def accept_plan(self, brief=True):
  if brief and not self.op('status')['state']['whiteboardCurrent']:self.brief()
  return self.op('accept-plan',{'stateRevision':self.op('status')['state']['stateRevision'],'planRevision':Store(self.root,self.task).load()['plan']['planRevision'],'criteria':{'path':'docs/criteria.md','version':'C1','sha256':file_hash(self.root,'docs/criteria.md'),'criterionIds':['C1']},'customerApproval':{'source':'isolated fixture operator','reference':'explicit unittest fixture scope'},'requiredNodes':['a','b'],'independentTests':[{'nodeId':'b','covers':['a']}]})
 def state(self,n='a'):return next(x for x in self.op('status')['state']['nodes'] if x['nodeId']==n)
 def dispatch(self,n='a'):
  a=self.op('dispatch',{'nodeId':n,'workerId':'worker-'+n})['assignment'];self.op('ack',a);return a
 def complete(self,a,report='complete'):
  self.op('run-check',{**a,'checkId':'ok'})
  self.op('report',{**a,'reportId':report,'kind':'complete','summary':'done','changedPaths':['src/'+a['nodeId']+'.py']})
  return self.op('verify',{'nodeId':a['nodeId']})

 def use_task(self,task):
  if not hasattr(self,'schedulers'):self.schedulers={}
  self.schedulers[self.task]=self.scheduler
  self.task=self.plan['taskId']=task
  if task in self.schedulers:self.scheduler=self.schedulers[task]
  else:self.initialize()

 def test_project_agent_binding_and_consent(self):
  self.config['roles']['a']['autoDispatch']=False
  self.use_task('manual')
  before=Store(self.root,self.task).document.read_bytes()
  missing=self.op('dispatch',{'nodeId':'a'})
  self.assertEqual((missing['status'],missing['agentAction']),('needs-worker','create'))
  self.assertNotIn('assignment',missing)
  self.assertEqual(Store(self.root,self.task).document.read_bytes(),before)
  def consent(worker):
   scope=dict(taskId=self.task,nodeId='a',roleId='a',workerId=worker,operation='implement',
              writeSet=['src/a.py'],planRevision=1,attemptNumber=1)
   return dict(nodeId='a',consent=scope,approvedConsentSha256=sha(encoded(scope)))
  first=self.op('dispatch',{**consent('host-1'),'workerId':'host-1'})
  self.assertEqual(first['agentAction'],'bind')
  self.op('stop',{**first['assignment'],'summary':'Stopped'})
  self.use_task('next')
  with self.assertRaisesRegex(Rejected,'Consent does not match'):
   self.op('dispatch',{**consent('candidate'),'workerId':'candidate'})
  fresh=self.op('dispatch',{**consent('host-1'),'workerId':'candidate'})
  self.assertEqual((fresh['agentAction'],fresh['assignment']['workerId']),('reuse','host-1'))
  self.assertNotIn('candidate',json.dumps(fresh))
  self.assertNotEqual(first['assignment']['token'],fresh['assignment']['token'])
  with self.assertRaises(Rejected):self.op('ack',first['assignment'])
  for command in ('ack','stop','report','run-check','git'):
   for wrong in (dict(taskId='manual'),dict(roleId='b')):
    with self.assertRaisesRegex(Rejected,'task or role mismatch'):
     self.op(command,{**fresh['assignment'],'action':'commit',**wrong})
  self.op('ack',fresh['assignment'])

 def test_agent_fifo_across_tasks_and_release(self):
  first=self.dispatch()
  self.use_task('z-waiting')
  queued=self.op('dispatch',{'nodeId':'a','workerId':'ignored'})
  self.assertEqual((queued['status'],queued['position'],queued['workerId']),('queued',1,first['workerId']))
  self.assertNotIn('assignment',queued)
  before=Store(self.root,self.task).document.read_bytes()
  self.assertEqual(self.op('dispatch',{'nodeId':'a'}),queued)
  self.assertEqual(Store(self.root,self.task).document.read_bytes(),before)
  self.assertEqual((self.state()['attemptNumber'],self.state()['active']),(0,False))
  self.use_task('a-waiting')
  self.assertEqual(self.op('dispatch',{'nodeId':'a'})['position'],2)
  self.use_task('case')
  released=self.complete(first)
  self.assertEqual(released['nextQueued']['taskId'],'z-waiting')
  self.assertNotIn('token',json.dumps(released))
  self.use_task('a-waiting')
  self.assertEqual(self.op('dispatch',{'nodeId':'a'})['position'],2)
  self.use_task('z-waiting')
  board=self.root/'docs/communication/whiteboards/z-waiting-r1.html'
  original=board.read_bytes();board.write_bytes(original+b'changed')
  with self.assertRaisesRegex(Rejected,'whiteboard'):self.op('dispatch',{'nodeId':'a'})
  board.write_bytes(original)
  actual=self.op('dispatch',{'nodeId':'a'})['assignment']
  self.assertEqual((actual['workerId'],actual['attemptId']),(first['workerId'],'a-1'))
  result=self.op('stop',{**actual,'summary':'Finished pending work'})
  self.assertEqual((result['nextQueued']['taskId'],result['nextQueued']['position']),('a-waiting',1))
  self.use_task('a-waiting')
  self.assertIsNone(self.op('cancel-queue',{'nodeId':'a'})['nextQueued'])
  self.assertEqual((self.state()['status'],self.state()['attemptNumber']),('pending',0))

 def test_expired_agent_restores_context_and_revokes_credentials(self):
  old=self.dispatch()
  self.op('run-check',{**old,'checkId':'ok'})
  progress={**old,'kind':'progress','reportId':'progress','summary':'First file ready'}
  self.op('report',progress)
  expire=dict(nodeId='a',workerId=old['workerId'],attemptId=old['attemptId'],reason='Host retired',confirmedStopped=True)
  self.use_task('later')
  self.op('dispatch',{'nodeId':'a'})
  with self.assertRaises(Rejected):self.op('expire-agent',expire)
  self.use_task('case')
  for bad in [dict(confirmedStopped=1),dict(reason=' '),dict(workerId='other'),dict(attemptId='a-2')]:
   with self.assertRaises(Rejected):self.op('expire-agent',{**expire,**bad})
  expired=self.op('expire-agent',expire)
  self.assertEqual(expired['nextQueued']['taskId'],'case')
  self.assertEqual(expired['handoff']['latestReport']['summary'],'First file ready')
  self.assertEqual(expired['handoff']['evidence'][0]['attemptId'],old['attemptId'])
  before=Store(self.root,self.task).document.read_bytes()
  for command in ['ack','report','run-check','stop']:
   with self.subTest(command=command), self.assertRaises(Rejected):self.op(command,{**progress,'checkId':'ok'})
  request=self.op('dispatch',{'nodeId':'a'})
  self.assertEqual((request['status'],request['agentAction']),('needs-worker','restore'))
  self.assertEqual(request['handoff']['expiryReason'],'Host retired')
  for hidden in [old['token'],self.scheduler,self.acceptance,'CredentialHash','environmentSnapshot','argv']:
   self.assertNotIn(hidden,json.dumps(request))
  with self.assertRaises(Rejected):self.op('dispatch',{'nodeId':'a','workerId':old['workerId']})
  self.assertEqual(before,Store(self.root,self.task).document.read_bytes())
  self.use_task('later')
  self.assertEqual(self.op('dispatch',{'nodeId':'a','workerId':'spare'})['position'],2)
  self.use_task('case')
  recovery=self.op('dispatch',{'nodeId':'a','workerId':'restored'})
  self.assertEqual(recovery['agentAction'],'restore')
  self.assertEqual(recovery['assignment']['attemptId'],'a-2')
  self.assertNotEqual(recovery['assignment']['token'],old['token'])
  self.assertEqual(self.state()['checkEvidence'],{})
  with self.assertRaises(Rejected):self.op('report',progress)
  self.op('ack',recovery['assignment'])
  self.assertEqual(self.complete(recovery['assignment'])['nextQueued']['taskId'],'later')

 def test_agent_retry_preserves_own_context_after_intervening_task(self):
  old=self.dispatch()
  self.op('run-check',{**old,'checkId':'ok'})
  self.op('report',{**old,'kind':'complete','summary':'Original output','reportId':'r'})
  self.op('verify',dict(nodeId='a',verdict='needs-work',summary='Original rework finding',
           criteriaResults=[dict(criterionId='C1',verdict='needs-work',summary='Missing detail',evidence=[])]))
  self.use_task('intervening')
  self.op('dispatch',dict(nodeId='a'))
  self.use_task('case')
  self.op('stop',{**old,'summary':'Original stopped'})
  retry=dict(nodeId='a',retryReason='Fix original finding')
  self.assertEqual(self.op('dispatch',retry)['position'],2)
  self.use_task('intervening')
  middle=self.dispatch()
  self.complete(middle)
  self.op('expire-agent',dict(nodeId='a',workerId=middle['workerId'],reason='Intervening host retired',
                              confirmedStopped=True))
  self.use_task('case')
  status=self.op('agent-status',dict(nodeId='a'))
  restored=self.op('dispatch',{**retry,'workerId':'new-host'})
  self.assertEqual(status['handoff'],restored['handoff'])
  context=restored['handoff']
  self.assertEqual(context['taskId'],'case')
  self.assertEqual(context['latestReport']['summary'],'Original output')
  self.assertEqual(context['acceptance']['summary'],'Original rework finding')
  self.assertEqual(context['evidence'][0]['attemptId'],old['attemptId'])
  self.assertEqual(context['expiryReason'],'Intervening host retired')

 def test_agent_queue_revision_and_busy_retry(self):
  old=self.dispatch()
  self.op('report',{**old,'kind':'complete','summary':'Ready','reportId':'r'})
  self.use_task('waiting')
  self.assertEqual(self.op('dispatch',{'nodeId':'a'})['status'],'queued')
  self.use_task('case')
  self.op('verify',dict(nodeId='a',verdict='needs-work',summary='Fix the output',
           criteriaResults=[dict(criterionId='C1',verdict='needs-work',summary='Missing check',evidence=[])]))
  self.assertEqual(self.op('agent-status',{'nodeId':'a'})['active']['status'],'blocked')
  self.op('expire-agent',dict(nodeId='a',workerId=old['workerId'],attemptId=old['attemptId'],
                              reason='Host was closed',confirmedStopped=True))
  with self.assertRaisesRegex(Rejected,'Retry'):
   self.op('dispatch',dict(nodeId='a',workerId='retry'))
  restored=self.op('dispatch',dict(nodeId='a',workerId='retry',retryReason='Rebuild from corrected source'))
  self.assertEqual(restored['handoff']['acceptance']['summary'],'Fix the output')
  self.use_task('waiting')
  self.put('docs/design.md','D2 replaces D1')
  self.op('revise',dict(affected=['a'],reason='New output',version='D2'))
  self.assertEqual(self.op('agent-status',{'nodeId':'a'})['queue'],[])
  self.assertEqual(self.state()['status'],'pending')
  with self.assertRaisesRegex(Rejected,'accept-plan'):self.op('dispatch',{'nodeId':'a'})

 def test_project_agent_lock_and_identity(self):
  self.put('docs/scheduling/notes.md','# Notes\nThe marker `<!-- ANS-TASK-EVENTS-V1` identifies generated tasks.')
  self.put('docs/scheduling/not-a-task/state.json','{}')
  for command in ['agent-status','cancel-queue','expire-agent']:
   with self.assertRaisesRegex(Rejected,'Scheduler credential'):
    operate(self.root,self.task,command,dict(nodeId='a',schedulerToken=self.acceptance))
  with Store(self.root,'_team').locked(), self.assertRaisesRegex(Rejected,'coordinator'):
   with Store(self.root,'_team').locked(timeout=0.025):self.fail('Lock was not exclusive')
  first=self.dispatch()
  self.complete(first)
  with self.assertRaisesRegex(Rejected,'another role'):
   self.op('dispatch',dict(nodeId='b',workerId=first['workerId']))
  self.op('expire-agent',dict(nodeId='a',workerId=first['workerId'],reason='Retired',confirmedStopped=True))
  held=Store(self.root,self.task).document.read_bytes()
  with self.assertRaisesRegex(Rejected,'Expired'):
   self.op('report',{**first,'reportId':'stale','kind':'progress','summary':'Late report'})
  with self.assertRaisesRegex(Rejected,'Expired'):
   self.op('dispatch',dict(nodeId='b',workerId=first['workerId']))
  self.assertEqual(held,Store(self.root,self.task).document.read_bytes())

 def test_agent_truncated_task_cannot_hide_an_active_worker(self):
  from personnel import task_records
  self.dispatch()
  page=Store(self.root,self.task).document
  self.use_task('second')
  page.write_bytes(page.read_bytes().split(b'<!-- ANS-TASK-EVENTS-V1')[0])
  with self.assertRaisesRegex(Rejected,'incomplete'):
   self.op('dispatch',dict(nodeId='a',workerId='other'))
  with self.assertRaisesRegex(Rejected,'incomplete'):
   list(task_records(self.root))
  page.write_bytes(b'<!-- ANS-TASK-EVENTS-V1')
  with self.assertRaisesRegex(Rejected,'incomplete'):
   list(task_records(self.root))

 def test_agent_concurrent_first_dispatch_binds_once_and_queues_the_rest(self):
  from concurrent.futures import ThreadPoolExecutor
  from threading import Barrier
  for task in ('next','other','last','case'):self.use_task(task)
  barrier=Barrier(len(self.schedulers))
  def dispatch(job):
   task,scheduler=job
   barrier.wait(timeout=5)
   return operate(self.root,task,'dispatch',dict(schedulerToken=scheduler,nodeId='a',workerId='host-'+task))
  with ThreadPoolExecutor(max_workers=len(self.schedulers)) as pool:
   results=list(pool.map(dispatch,self.schedulers.items()))
  first,=[r['assignment'] for r in results if 'assignment' in r]
  self.assertEqual(first['agentAction'],'bind')
  waiting=[r for r in results if r['status']=='queued']
  self.assertEqual(sorted(r['position'] for r in waiting),[1,2,3])
  self.assertEqual({r['workerId'] for r in waiting},{first['workerId']})
  status=self.op('agent-status',dict(nodeId='a'))
  self.assertEqual(status['active']['taskId'],first['taskId'])
  self.assertEqual([r['taskId'] for r in status['queue']],
                   [r['taskId'] for r in sorted(waiting,key=lambda r:r['position'])])

 def legacy_agent(self,worker,active):
  store=Store(self.root,self.task);bundle=store.load();state=bundle['state']['nodes'][0]
  token='legacy-'+worker
  state.update(active=active,attemptId='a-1',attemptNumber=1,workerId=worker,
               assignmentCredentialHash=sha(token.encode()),status='running' if active else 'blocked')
  store.commit(bundle,'assigned','Simulated assignment made before durable binding','a')
  return dict(nodeId='a',workerId=worker,attemptId='a-1',token=token)

 def test_agent_legacy_conflicts_can_stop_without_duplicate_dispatch(self):
  first=self.legacy_agent('legacy-1',True)
  self.use_task('secondary')
  second=self.legacy_agent('legacy-2',True)
  self.use_task('third')
  with self.assertRaisesRegex(Rejected,'Multiple active'):self.op('dispatch',dict(nodeId='a',workerId='third'))
  self.use_task('case')
  self.assertIn('agentWarning',self.op('stop',{**first,'summary':'Stop old copy'}))
  self.use_task('secondary')
  self.assertEqual(self.op('agent-status',dict(nodeId='a'))['workerId'],second['workerId'])
  self.op('stop',{**second,'summary':'Stop second copy'})
  self.use_task('case');self.brief()
  self.use_task('third')
  self.assertEqual(self.op('dispatch',dict(nodeId='a'))['assignment']['workerId'],'legacy-2')

 def test_agent_legacy_idle_history_never_revives_an_old_host(self):
  self.legacy_agent('legacy-1',False)
  self.use_task('secondary')
  self.legacy_agent('legacy-2',False)
  self.use_task('third')
  def assert_restore():
   result=self.op('dispatch',dict(nodeId='a'))
   self.assertEqual((result['status'],result['agentAction']),('needs-worker','restore'))
   for worker in ('legacy-1','legacy-2'):
    with self.assertRaisesRegex(Rejected,'new workerId'):
     self.op('dispatch',dict(nodeId='a',workerId=worker))
  assert_restore()
  new=self.op('dispatch',dict(nodeId='a',workerId='new'))['assignment']
  self.assertEqual(new['agentAction'],'restore')
  self.op('stop',{**new,'summary':'Stopped new copy'})
  self.use_task('secondary');self.brief()
  self.assertEqual(self.op('agent-status',dict(nodeId='a'))['workerId'],'new')
  self.op('expire-agent',dict(nodeId='a',workerId='new',confirmedStopped=True,reason='Retired'))
  self.use_task('case');self.brief()
  self.use_task('fourth')
  assert_restore()

 def test_whiteboard_required_for_each_plan_and_pinned_to_presented_content(self):
  self.task='walkthrough';self.plan['taskId']=self.task;self.initialize(accept=False)
  self.accept_plan(brief=False)
  with self.assertRaisesRegex(Rejected,'whiteboard'):self.dispatch()
  req={'schedulerToken':self.scheduler,'problem':'Input was lost','solution':'Save before leaving','solutionType':'design'}
  for missing in ('problem','solution','schedulerToken'):
   with self.assertRaises(Rejected):self.op('whiteboard',{k:v for k,v in req.items() if k!=missing})
  with patch('webbrowser.open_new_tab',return_value=True):
   result=self.op('open-whiteboard',req)
  self.assertNotIn(self.scheduler,(self.root/result['whiteboard']).read_text(encoding='utf8'))
  with self.assertRaisesRegex(Rejected,'whiteboard'):self.dispatch()
  receipt=dict(schedulerToken=self.scheduler,planRevision=1,whiteboardSha256=result['whiteboardSha256'],reference='Fixture discussion #1')
  for invalid in [dict(reference=' '),dict(reference='<reference>'),dict(whiteboardSha256='wrong'),dict(planRevision=2),dict(schedulerToken=self.acceptance)]:
   with self.assertRaises(Rejected):self.op('record-briefing',{**receipt,**invalid})
  self.op('record-briefing',receipt)
  self.assertTrue(self.op('status')['state']['whiteboardCurrent'])
  self.op('whiteboard',{**req,'solution':'Save on every edit'})
  self.assertFalse(self.op('status')['state']['whiteboardCurrent'])
  with self.assertRaisesRegex(Rejected,'whiteboard'):self.dispatch()
  with self.assertRaises(Rejected):self.op('record-briefing',receipt)
  self.brief()
  self.put('docs/design.md','revised design')
  self.assertFalse(self.op('status')['state']['whiteboardCurrent'])
  self.op('revise',{'version':'D2','affected':['a'],'reason':'Adjust save policy'})
  self.accept_plan(brief=False)
  self.assertNotIn('whiteboardBriefing',self.op('status')['state'])
  with self.assertRaisesRegex(Rejected,'whiteboard'):self.dispatch()
  with self.assertRaises(Rejected):self.op('record-briefing',receipt)
  self.brief()
  self.assertTrue(self.dispatch()['attemptId'])

 def test_worker_cannot_self_verify_or_dispatch(self):
  a=self.dispatch();self.op('run-check',{**a,'checkId':'ok'});self.op('report',{**a,'reportId':'r','kind':'complete','summary':'done'})
  with self.assertRaises(Rejected):operate(self.root,self.task,'verify',{'nodeId':'a',**a})
  with self.assertRaises(Rejected):operate(self.root,self.task,'dispatch',{'nodeId':'b','workerId':'self','schedulerToken':a['token']})
  self.assertNotIn('coordinatorTokenHash',self.op('status')['state'])
 def test_lifecycle_and_dependency_release(self):
  with self.assertRaises(Rejected):self.dispatch('b')
  a=self.dispatch();self.complete(a);b=self.dispatch('b');self.complete(b,'b-done')
  self.assertTrue(all(n['status']=='verified' for n in self.op('status')['state']['nodes']))
 def test_configuration_and_boundary_pinning(self):
  self.put('.ans/project.json',json.dumps({**self.config,'extra':'tamper'}))
  with self.assertRaises(Rejected):self.dispatch()
 def test_dispatch_requires_explicit_consent_without_auto(self):
  self.task='manual';self.plan['taskId']=self.task;self.config['roles']['a']['autoDispatch']=False;self.initialize()
  with self.assertRaises(Rejected):self.dispatch()
  receipt={'taskId':self.task,'nodeId':'a','roleId':'a','workerId':'w','operation':'implement','writeSet':['src/a.py'],'planRevision':1,'attemptNumber':1}
  self.put('.ans/consent.json',json.dumps(receipt))
  result=self.op('dispatch',{'nodeId':'a','workerId':'w','consentPath':'.ans/consent.json','approvedConsentSha256':file_hash(self.root,'.ans/consent.json')})
  self.assertEqual(result['assignment']['roleId'],'a')
  self.op('stop',{**result['assignment'],'summary':'first activation stopped'})
  with self.assertRaises(Rejected):self.op('dispatch',{'nodeId':'a','workerId':'w','retryReason':'retry needs new consent','consentPath':'.ans/consent.json','approvedConsentSha256':file_hash(self.root,'.ans/consent.json')})
  next_receipt={**receipt,'attemptNumber':2}
  approved=sha(encoded(next_receipt))
  result=self.op('dispatch',{'nodeId':'a','workerId':'w','retryReason':'approved retry','consent':next_receipt,'approvedConsentSha256':approved})
  self.assertEqual(result['assignment']['attemptId'],'a-2')
  self.assertEqual(self.state()['authorization'],{'kind':'explicit-consent','sha256':approved})
 def test_worker_locked_and_revisions_required(self):
  a=self.op('dispatch',{'nodeId':'a','workerId':'worker'})['assignment']
  with self.assertRaises(Rejected):self.op('run-check',{**a,'checkId':'ok'})
  with self.assertRaises(Rejected):self.op('dispatch',{'nodeId':'a','workerId':'other'})
  with self.assertRaises(Rejected):self.op('ack',{**a,'revisions':{'design':'wrong'}})
 def test_duplicate_report_is_idempotent(self):
  a=self.dispatch();req={**a,'reportId':'r1','kind':'progress','summary':'working'}
  self.op('report',req);seq=self.op('status')['state']['lastEventSeq'];res=self.op('report',req)
  self.assertEqual(res['status'],'duplicate');self.assertEqual(seq,self.op('status')['state']['lastEventSeq'])
  with self.assertRaises(Rejected):self.op('report',{**req,'summary':'different'})
 def test_revision_holds_active_writer_and_rejects_old_report(self):
  a=self.dispatch();self.put('docs/design.md','D2 changed')
  self.op('revise',{'version':'D2','affected':['a'],'reason':'correct contract'})
  self.assertTrue(self.state()['active']);self.assertEqual(self.state('b')['assignedRevisions']['design'],'D2')
  with self.assertRaises(Rejected):self.dispatch()
  res=self.op('report',{**a,'reportId':'old','kind':'complete','summary':'late D1'})
  self.assertFalse(res['accepted']);self.assertNotEqual(self.state()['status'],'verified')
  self.op('stop',{**a,'summary':'Stopped old attempt'})
  self.accept_plan()
  fresh=self.dispatch();self.assertNotEqual(a['attemptId'],fresh['attemptId']);self.assertEqual(fresh['revisions']['design'],'D2')
 def test_failed_or_stale_evidence_never_verifies(self):
  a=self.dispatch();self.op('run-check',{**a,'checkId':'ok'});self.op('report',{**a,'reportId':'done','kind':'complete','summary':'done'})
  self.put('src/a.py','value=3')
  with self.assertRaises(Rejected):self.op('verify',{'nodeId':'a'})
 def test_scope_escape_rejected(self):
  a=self.dispatch();res=self.op('report',{**a,'reportId':'bad','kind':'complete','summary':'bad','changedPaths':['src/b.py']})
  self.assertFalse(res['accepted']);self.assertEqual(self.state()['status'],'running')
 def test_atomic_write_failure_preserves_previous_record(self):
  a=self.dispatch()
  before=(Store(self.root,self.task).document).read_bytes()
  with patch.object(Store,'materialize',side_effect=OSError('simulated interrupted replacement')):
   with self.assertRaises(OSError):self.op('report',{**a,'reportId':'r','kind':'progress','summary':'saved in log'})
  self.assertEqual((Store(self.root,self.task).document).read_bytes(),before)
  recovered=self.op('recover');self.assertEqual(recovered['state']['nodes'][0]['status'],'running')
  self.assertNotIn('latestReport',recovered['state']['nodes'][0])
 def test_tamper_partial_record_and_lock(self):
  store=Store(self.root,self.task)
  with store.locked():
   with self.assertRaises(Rejected):
    with Store(self.root,self.task).locked():pass
  with store.document.open('ab') as f:f.write(b'partial')
  with self.assertRaises(Rejected):self.op('recover')
 def test_rejects_widened_plan_and_cycles(self):
  self.task='invalid';self.plan['taskId']=self.task;self.plan['nodes'][0]['writeSet'].append('src/b.py')
  with self.assertRaises(Rejected):self.initialize()
 def test_missing_checks_and_actual_failed_check(self):
  self.task='failure';self.plan['taskId']=self.task
  self.config['roles']['a']['checks']['ok']['argv']=[sys.executable,'-c','raise SystemExit(7)']
  self.initialize();a=self.dispatch()
  self.op('report',{**a,'reportId':'no-evidence','kind':'complete','summary':'claims completion'})
  with self.assertRaises(Rejected):self.op('verify',{'nodeId':'a'})
  result=self.op('run-check',{**a,'checkId':'ok'})
  self.assertEqual(result['status'],'check-failed');self.assertEqual(result['evidence']['exitCode'],7)
  with self.assertRaises(Rejected):self.op('verify',{'nodeId':'a'})
 def test_stale_prerequisite_blocks_dispatch(self):
  a=self.dispatch();self.complete(a);self.put('src/a.py','value=99')
  with self.assertRaises(Rejected):self.dispatch('b')
 def test_revised_graph_cycle_rejected_without_commit(self):
  seq=self.op('status')['state']['lastEventSeq'];self.put('docs/design.md','D2')
  with self.assertRaises(Rejected):self.op('revise',{'version':'D2','affected':['a'],'dependencies':{'a':['b']},'reason':'cycle'})
  self.assertEqual(self.op('status')['state']['lastEventSeq'],seq)
 def test_requirement_revision_needs_its_own_permission(self):
  self.put('docs/requirements.md','R2')
  with self.assertRaises(Rejected):self.op('revise',{'document':'requirement','version':'R2','affected':['a'],'reason':'new intent'})
 def test_generated_document_symlink_rejected(self):
  store=Store(self.root,self.task);record=store.document;saved=record.read_bytes();record.unlink()
  with tempfile.TemporaryDirectory() as outside, linked_path(record, Path(outside)/'missing.md'):
   with self.assertRaisesRegex(Rejected,'Symlink'):self.op('recover')
  record.write_bytes(saved)
 def test_board_and_dashboard_agree(self):
  from serve_dashboard import Dashboard
  a=self.dispatch();self.complete(a)
  snapshot=Dashboard(self.root).snapshot();self.assertEqual(snapshot['issues'],[])
  self.assertEqual(next(n for n in snapshot['tasks'] if n['nodeId']=='a')['status'],'verified')
  document=Store(self.root,self.task).document
  self.assertIn('| a | a | verified |',document.read_text(encoding='utf-8'))
  self.assertEqual(list((self.root/'docs/scheduling').glob('*.md')),[document])
  self.assertFalse((self.root/'docs/scheduling/case/plan.json').exists())

 def test_two_tasks_have_separate_git_readable_records(self):
  first=Store(self.root,self.task).document
  self.task='second';self.plan['taskId']=self.task;self.initialize()
  second=Store(self.root,self.task).document
  self.assertEqual({p.name for p in first.parent.glob('*.md')},{'case.md','second.md'})
  self.assertIn('## 变化记录',second.read_text(encoding='utf-8'))
  self.assertTrue((self.root/'.ans/runtime/.gitignore').exists())
  self.assertFalse((self.root/'docs/scheduling/second').exists())

 def test_git_copy_requires_fresh_local_check_evidence(self):
  assignment=self.dispatch();self.complete(assignment)
  second_root=Path(self.tmp.name).parent/(Path(self.tmp.name).name+'-git-copy')
  self.addCleanup(lambda:shutil.rmtree(second_root,ignore_errors=True))
  shutil.copytree(self.root,second_root,ignore=shutil.ignore_patterns('runtime'))
  from_second=Store(second_root,self.task)
  self.assertEqual(from_second.load()['state']['nodes'][0]['status'],'verified')
  from serve_dashboard import Dashboard
  snapshot=Dashboard(second_root).snapshot()
  self.assertEqual(next(row for row in snapshot['tasks'] if row['nodeId']=='a')['status'],'inconsistent')
  self.assertTrue(any('evidence' in issue['message'] for issue in snapshot['issues']))
  with self.assertRaisesRegex(Rejected,'evidence is unavailable'):
   operate(second_root,self.task,'dispatch',{'nodeId':'b','workerId':'other','schedulerToken':self.scheduler})

 def test_git_merges_different_tasks_and_stops_same_task_conflict(self):
  def git(root,*args,check=True):
   result=subprocess.run(['git','-C',str(root),'-c','user.name=ANS Test','-c','user.email=ans-test@example.invalid',*args],text=True,capture_output=True,check=check)
   return result
  git(self.root,'init','-q')
  git(self.root,'add','--','docs','src','.ans/project.json','role-cards')
  git(self.root,'commit','-qm','initial task')
  second_root=self.root.parent/(self.root.name+'-git-branch')
  self.addCleanup(lambda:shutil.rmtree(second_root,ignore_errors=True))
  subprocess.run(['git','clone','-q',str(self.root),str(second_root)],check=True)
  self.task='local-task';self.plan['taskId']=self.task;self.initialize()
  git(self.root,'add','--','docs/scheduling/local-task.md','docs/communication/whiteboards/local-task-r1.html')
  git(self.root,'commit','-qm','local task')
  remote_plan=json.loads(json.dumps(self.plan));remote_plan['taskId']='other-task'
  operate(second_root,'other-task','init',{'configPath':'.ans/project.json','approvedConfigSha256':file_hash(second_root,'.ans/project.json'),'plan':remote_plan})
  git(second_root,'add','--','docs/scheduling/other-task.md')
  git(second_root,'commit','-qm','other task')
  git(second_root,'fetch','-q',str(self.root),'HEAD')
  git(second_root,'merge','-q','--no-ff','FETCH_HEAD','-m','merge separate tasks')
  self.assertEqual({p.stem for p in (second_root/'docs/scheduling').glob('*.md')},{'case','local-task','other-task'})
  self.assertEqual(Store(second_root,'local-task').load()['plan']['taskId'],'local-task')

  first=self.op('dispatch',{'nodeId':'a','workerId':'first'})
  git(self.root,'add','--','docs/scheduling/local-task.md')
  git(self.root,'commit','-qm','first assignment')
  other=operate(second_root,'local-task','dispatch',{'nodeId':'a','workerId':'second','schedulerToken':self.scheduler})
  self.assertEqual(other['assignment']['workerId'],'second')
  git(second_root,'add','--','docs/scheduling/local-task.md')
  git(second_root,'commit','-qm','competing assignment')
  git(second_root,'fetch','-q',str(self.root),'HEAD')
  result=git(second_root,'merge','--no-ff','FETCH_HEAD','-m','must conflict',check=False)
  self.assertNotEqual(result.returncode,0)
  with self.assertRaises(Rejected):Store(second_root,'local-task').load()

 def test_manual_change_or_merge_conflict_is_not_accepted(self):
  document=Store(self.root,self.task).document
  document.write_text(document.read_text(encoding='utf-8').replace('| pending |','| verified |',1),encoding='utf-8')
  with self.assertRaises(Rejected):self.op('status')
  document.write_text('<<<<<<< ours\n'+document.read_text(encoding='utf-8')+'=======\nother\n>>>>>>> theirs\n',encoding='utf-8')
  with self.assertRaises(Rejected):self.op('status')

 def test_git_checkout_crlf_keeps_the_same_task_history(self):
  document=Store(self.root,self.task).document
  document.write_bytes(document.read_bytes().replace(b'\n',b'\r\n'))
  self.assertEqual(self.op('status')['state']['lastEventSeq'],3)  # init, walkthrough and acceptance
  self.dispatch()
  self.assertEqual(self.state()['status'],'running')
  self.assertNotIn(b'\r\n',document.read_bytes())

 def test_cli_reads_request_from_standard_input(self):
  script=Path(__file__).parents[1]/'task_ops.py'
  result=subprocess.run([sys.executable,str(script),'--root',str(self.root),'--task',self.task,'status','--request','-'],input='{}',text=True,capture_output=True,check=True)
  self.assertEqual(json.loads(result.stdout)['state']['taskId'],self.task)

 def test_common_directory_allows_new_file_without_boundary_rewrite(self):
  self.task='common';self.plan['taskId']=self.task
  boundary='# Section 1\n| directory | `src/common/a/` | private framework |'
  self.put('role-cards/a/boundary.md',boundary)
  path='src/common/a/validation.py'
  self.config['roles']['a']['writeFiles']=[path]
  self.plan['nodes'][0]['writeSet']=[path]
  self.initialize();assignment=self.dispatch()
  self.put(path,'def valid(value):\n return bool(value)\n')
  self.op('run-check',{**assignment,'checkId':'ok'})
  self.op('report',{**assignment,'reportId':'new-helper','kind':'complete','summary':'created helper','changedPaths':[path]})
  self.op('verify',{'nodeId':'a'})
  self.assertEqual(self.state()['status'],'verified')
  self.assertEqual((self.root/'role-cards/a/boundary.md').read_text(),boundary)

 def test_directory_ownership_keeps_task_write_set_exact(self):
  self.task='narrow';self.plan['taskId']=self.task
  self.put('role-cards/a/boundary.md','# Section 1\n| directory | `src/common/a/` | private |')
  path='src/common/a/selected.py';self.put(path,'value=1')
  self.config['roles']['a']['writeFiles']=[path];self.plan['nodes'][0]['writeSet']=[path]
  self.initialize();assignment=self.dispatch()
  report=self.op('report',{**assignment,'reportId':'outside-task','kind':'complete','summary':'unplanned helper','changedPaths':['src/common/a/extra.py']})
  self.assertFalse(report['accepted'])

 def test_common_and_test_directories_are_supported(self):
  for directory in ['src/common/shared/', 'common/a/', 'test/test-role/', 'tests/project/shared/']:
   with self.subTest(directory=directory):
    self.put('role-cards/a/boundary.md','# Section 1\n| directory | `'+directory+'` | owned |')
    self.config['roles']['a']['writeFiles']=[directory+'nested/new.py']
    roles_valid(self.root,self.config)

 def test_directory_grant_does_not_cover_sibling_or_broad_root(self):
  for directory,path in [('src/common/a/','src/common/ab/file.py'),('src/common/','src/common/a/file.py'),('src/','src/a.py'),('test/','test/a/check.py')]:
   with self.subTest(directory=directory,path=path):
    self.put('role-cards/a/boundary.md','# Section 1\n| directory | `'+directory+'` | owned |')
    self.config['roles']['a']['writeFiles']=[path]
    with self.assertRaises(Rejected):roles_valid(self.root,self.config)

 def test_overlapping_directory_and_file_ownership_is_rejected(self):
  self.put('role-cards/a/boundary.md','# Section 1\n| directory | `src/common/a/` | owned |')
  self.config['roles']['a']['writeFiles']=['src/common/a/one.py']
  for entry,path in [('src/common/a/nested/','src/common/a/nested/two.py'),('src/common/a/two.py','src/common/a/two.py')]:
   with self.subTest(entry=entry):
    self.put('role-cards/b/boundary.md','# Section 1\n| scope | `'+entry+'` | other owner |')
    self.config['roles']['b']['writeFiles']=[path]
    with self.assertRaisesRegex(Rejected,'overlapping'):roles_valid(self.root,self.config)

 def test_directory_scope_rejects_traversal_and_symlinks(self):
  self.put('role-cards/a/boundary.md','# Section 1\n| directory | `src/common/a/` | owned |')
  for path in ['src/common/a/../b/file.py','src/common/a//file.py']:
   with self.subTest(path=path):
    self.config['roles']['a']['writeFiles']=[path]
    with self.assertRaises(Rejected):roles_valid(self.root,self.config)
  (self.root/'src/common').mkdir()
  with linked_path(self.root/'src/common/a',self.root/'src',directory=True):
   self.config['roles']['a']['writeFiles']=['src/common/a/a.py']
   with self.assertRaisesRegex(Rejected,'Symlink'):roles_valid(self.root,self.config)

 def test_init_requires_pinned_separate_acceptance_authority(self):
  self.task='new';self.plan['taskId']='new'
  request={**self.request,'plan':self.plan}
  for extra in [{'acceptanceAuthority':{}},{'acceptanceToken':self.acceptance},{'coordinatorToken':'x'*64},{'schedulerToken':self.acceptance}]:
   with self.subTest(extra=list(extra)):
    with self.assertRaises(Rejected):operate(self.root,self.task,'init',{**request,**extra})
  config=dict(self.config);config.pop('acceptanceAuthority');self.put('.ans/no-authority.json',json.dumps(config))
  with self.assertRaisesRegex(Rejected,'acceptanceAuthority'):
   operate(self.root,self.task,'init',{**request,'configPath':'.ans/no-authority.json','approvedConfigSha256':file_hash(self.root,'.ans/no-authority.json')})
  raw=Store(self.root,'case').document.read_text(encoding='utf-8')
  self.assertNotIn('coordinatorTokenHash',raw);self.assertNotIn('tokenHash',raw)
  self.assertNotIn(self.scheduler,raw);self.assertNotIn(self.acceptance,raw)
 def test_scheduler_and_worker_cannot_accept_plan_or_verify(self):
  assignment=self.dispatch()
  for token in [self.scheduler,assignment['token'],'cloud-project-key','forged']:
   for command in ['accept-plan','verify']:
    with self.subTest(command=command):
     with self.assertRaisesRegex(Rejected,'acceptance credential'):
      operate(self.root,self.task,command,{'acceptanceToken':token,'roleId':'acceptance','scope':'acceptance','nodeId':'a'})
  for command in ['dispatch','revise','recover']:
   with self.assertRaisesRegex(Rejected,'Scheduler credential'):
    operate(self.root,self.task,command,{'schedulerToken':self.acceptance,'nodeId':'b'})
 def test_preflight_is_required_and_stale_requests_do_not_commit(self):
  self.task='unapproved';self.plan['taskId']=self.task;self.initialize(accept=False)
  seq=self.op('status')['state']['stateRevision']
  with self.assertRaisesRegex(Rejected,'accept-plan'):self.dispatch()
  self.accept_plan();a=self.dispatch();self.op('run-check',{**a,'checkId':'ok'})
  self.op('report',{**a,'reportId':'done','kind':'complete','summary':'done'})
  seq=self.op('status')['state']['stateRevision']
  with self.assertRaisesRegex(Rejected,'stateRevision'):self.op('verify',{'nodeId':'a','stateRevision':seq-1})
  with self.assertRaisesRegex(Rejected,'candidate'):self.op('verify',{'nodeId':'a','candidate':'old'})
  with self.assertRaisesRegex(Rejected,'criteria'):self.op('verify',{'nodeId':'a','criteriaVersion':'old'})
  self.assertEqual(self.op('status')['state']['stateRevision'],seq)
 def test_missing_evidence_and_needs_work_keep_reservations(self):
  a=self.dispatch();self.op('report',{**a,'reportId':'claim','kind':'complete','summary':'needs checks'})
  for verdict in ['missing-evidence','needs-work']:
   self.op('verify',{'nodeId':'a','verdict':verdict,'summary':'C1 incomplete','criteriaResults':[{'criterionId':'C1','verdict':verdict,'summary':'check missing','evidence':[]}]})
   self.assertTrue(self.state()['active'])
   self.assertFalse(self.op('status')['state']['taskComplete'])
   with self.assertRaises(Rejected):self.dispatch('b')
   if verdict=='missing-evidence':
    self.assertEqual(self.state()['status'],'awaiting-verification')
   else:
    self.assertEqual(self.state()['status'],'blocked')
  with self.assertRaisesRegex(Rejected,'new authorized attempt'):self.op('run-check',{**a,'checkId':'ok'})
  with self.assertRaises(Rejected):self.op('report',{**a,'reportId':'claim-again','kind':'complete','summary':'same attempt'})
  self.op('stop',{**a,'summary':'confirmed stopped'})
  with self.assertRaisesRegex(Rejected,'Retry'):self.dispatch()
  fresh=self.op('dispatch',{'nodeId':'a','workerId':'replacement','retryReason':'fixed implementation'})['assignment']
  self.op('ack',fresh);self.complete(fresh,'retry-complete')
  self.assertEqual(self.state()['attemptNumber'],2)
  self.assertNotIn('tokenHash',Store(self.root,self.task).document.read_text(encoding='utf-8'))
 def test_supplement_missing_evidence_in_same_attempt(self):
  a=self.dispatch();self.op('report',{**a,'reportId':'claim','kind':'complete','summary':'completion awaiting evidence'})
  self.op('verify',{'nodeId':'a','verdict':'missing-evidence','summary':'no run yet','criteriaResults':[{'criterionId':'C1','verdict':'missing-evidence','summary':'run required check','evidence':[]}]})
  self.op('run-check',{**a,'checkId':'ok'});self.op('verify',{'nodeId':'a'})
  self.assertEqual(self.state()['status'],'verified')
  self.assertEqual([a['verdict'] for a in self.state()['acceptanceHistory']],['missing-evidence','pass'])
 def test_actual_producer_environment_and_failure_history(self):
  self.task='history';self.plan['taskId']=self.task
  self.config['roles']['a']['checks']['ok']['argv']=[sys.executable,'-c','from pathlib import Path;raise SystemExit(0 if Path("marker").exists() else 9)']
  self.initialize();a=self.dispatch()
  first=self.op('run-check',{**a,'checkId':'ok','producer':{'roleId':'b'}})
  self.assertEqual(first['evidence']['exitCode'],9)
  self.put('marker','ready');last=self.op('run-check',{**a,'checkId':'ok'})
  evidence=last['evidence'];self.assertEqual(evidence['producer'],{k:a[k] for k in ['roleId','workerId','nodeId','attemptId']})
  self.assertIn('executableHash',evidence['environment']);self.assertTrue(evidence['startedAt']<=evidence['finishedAt'])
  self.op('report',{**a,'reportId':'complete','kind':'complete','summary':'actual retry passed'})
  self.op('verify',{'nodeId':'a'})
  self.assertEqual([e['exitCode'] for e in self.state()['checkHistory']],[9,0])
  with patch('os.environ',{**os.environ,'NODE_OPTIONS':'--new-environment'}):
   self.assertTrue(self.state()['currentAcceptanceValid'])
 def test_changed_candidate_check_and_timeout_fail(self):
  for name,code in [('mutate','from pathlib import Path;Path("src/a.py").write_text("changed")'),('timeout','import time;time.sleep(2)')]:
   with self.subTest(name=name):
    self.task=name;self.plan['taskId']=name;self.config['roles']['a']['checks']['ok']={'argv':[sys.executable,'-c',code],'timeoutSeconds':1};self.initialize();a=self.dispatch()
    result=self.op('run-check',{**a,'checkId':'ok'})
    self.assertEqual(result['status'],'check-failed')
    if name=='timeout':self.assertEqual(result['evidence']['exitCode'],124)
    else:self.assertFalse(result['evidence']['candidateUnchanged'])
    self.op('stop',{**a,'summary':'Release the role before the next independent failure case'})
 def test_transitive_ancestor_log_loss_invalidates_complete(self):
  a=self.dispatch();self.complete(a);b=self.dispatch('b');self.complete(b,'b-complete')
  self.assertTrue(self.op('status')['state']['taskComplete'])
  evidence=self.state()['checkEvidence']['ok'];(self.root/evidence['path']).unlink()
  self.assertFalse(self.state('b')['currentAcceptanceValid'])
  self.assertFalse(self.op('status')['state']['taskComplete'])
  self.assertEqual(self.state('b')['acceptance']['verdict'],'pass')
 def test_criteria_and_acceptance_role_change_invalidate_pass(self):
  a=self.dispatch();self.complete(a)
  self.put('docs/criteria.md','C2 changed')
  self.assertFalse(self.state()['currentAcceptanceValid'])
  with self.assertRaises(Rejected):self.dispatch('b')
  self.put('docs/criteria.md','C1: current candidate and real check pass')
  self.put('role-cards/acceptance/role-card.md','changed role')
  self.assertFalse(self.state()['currentAcceptanceValid'])
 def test_pass_requires_current_outputs_and_real_evidence_references(self):
  a=self.dispatch();self.op('run-check',{**a,'checkId':'ok'});self.op('report',{**a,'reportId':'done','kind':'complete','summary':'done'})
  with self.assertRaises(Rejected):self.op('verify',{'nodeId':'a','criteriaResults':[{'criterionId':'C1','verdict':'pass','evidence':[{'kind':'check','checkId':'ok','sha256':'fake'}]}]})
  (self.root/'src/a.py').unlink()
  with self.assertRaises(Rejected):self.op('verify',{'nodeId':'a'})
 def test_status_redacts_current_and_historical_credentials(self):
  a=self.dispatch();self.op('stop',{**a,'summary':'stop'})
  self.op('dispatch',{'nodeId':'a','workerId':'retry','retryReason':'new worker'})
  data=json.dumps(self.op('status'))
  for key in ['credentialHash','CredentialHash','tokenHash','TokenHash',self.scheduler,self.acceptance,a['token']]:self.assertNotIn(key,data)
  raw=Store(self.root,self.task).load()['state']
  self.assertIn('assignmentCredentialHash',raw['nodes'][0]['previousAttempts'][0])
 def test_legacy_markdown_and_json_are_read_only(self):
  original=Store(self.root,self.task).load();legacy=json.loads(json.dumps(original));legacy['plan']['taskId']='old';legacy['state']['taskId']='old';legacy['state']['schemaVersion']=1
  legacy['state']['coordinatorTokenHash']=sha(b'old-token');legacy['state'].pop('schedulerCredentialHash');legacy['state'].pop('acceptanceAuthority');legacy['state'].pop('planAcceptance')
  store=Store(self.root,'old');store.commit(legacy,'initialized','legacy fixture')
  self.assertTrue(operate(self.root,'old','status',{})['state']['legacyReadOnly'])
  for command in ['dispatch','revise','ack','report','stop','run-check','verify','accept-plan','recover']:
   with self.assertRaisesRegex(Rejected,'Legacy task is read-only'):operate(self.root,'old',command,{})
  legacy['plan']['taskId']='json';legacy['state']['taskId']='json'
  self.put('docs/scheduling/json/plan.json',json.dumps(legacy['plan']));self.put('docs/scheduling/json/state.json',json.dumps(legacy['state']))
  self.assertTrue(operate(self.root,'json','status',{})['state']['legacyReadOnly'])
 def test_cross_role_plan_requires_genuine_independent_test_coverage(self):
  store=Store(self.root,self.task);bundle=store.load();request={'acceptanceToken':self.acceptance,'stateRevision':bundle['state']['stateRevision'],'planRevision':1,'criteria':bundle['state']['planAcceptance']['criteria'],'customerApproval':{'source':'operator','reference':'fixture'},'requiredNodes':['a','b'],'independentTests':[]}
  with self.assertRaisesRegex(Rejected,'independent test coverage'):operate(self.root,self.task,'accept-plan',request)
  request['independentTests']=[{'nodeId':'a','covers':['b']}]
  with self.assertRaisesRegex(Rejected,'independent-test role'):operate(self.root,self.task,'accept-plan',request)

 def test_execution_environment_uses_declared_path_and_root_cwd(self):
  self.task='path';self.plan['taskId']=self.task
  executable,argv=probe(self.root,self.root/'bin','actual-declared-path')
  self.config['roles']['a']['checks']['ok']={'argv':argv,'env':{'PATH':'bin','PYTHONDONTWRITEBYTECODE':'0'}}
  self.initialize();a=self.dispatch();result=self.op('run-check',{**a,'checkId':'ok'})
  self.assertEqual(result['evidence']['exitCode'],0)
  self.assertEqual(result['evidence']['environment']['executable'],str(executable))
  self.assertEqual((self.root/result['evidence']['path']).read_text(encoding='ascii'),'actual-declared-path\n')
  self.assertEqual(result['evidence']['environment']['executableHash'],file_hash(self.root,executable.relative_to(self.root).as_posix()))
  executable.write_bytes(b'changed')
  self.op('report',{**a,'reportId':'path-complete','kind':'complete','summary':'completed'})
  with self.assertRaisesRegex(Rejected,'environment'):self.op('verify',{'nodeId':'a'})
 def test_formal_missing_evidence_can_record_lost_ancestor_logs(self):
  a=self.dispatch();self.complete(a);b=self.dispatch('b')
  self.op('run-check',{**b,'checkId':'ok'});self.op('report',{**b,'reportId':'test-complete','kind':'complete','summary':'test complete'})
  (self.root/self.state()['checkEvidence']['ok']['path']).unlink()
  with self.assertRaises(Rejected):self.op('verify',{'nodeId':'b'})
  result=self.op('verify',{'nodeId':'b','verdict':'missing-evidence','summary':'ancestor log unavailable','criteriaResults':[{'criterionId':'C1','verdict':'missing-evidence','summary':'restore ancestor evidence','evidence':[]}]})
  self.assertEqual(result['status'],'ok');self.assertTrue(self.state('b')['active'])
 def test_nonimpact_revision_is_rechecked_by_new_preflight(self):
  a=self.dispatch();self.complete(a)
  self.put('docs/design.md','D2 changes test reporting only')
  self.op('revise',{'version':'D2','affected':['b'],'reason':'test-only reporting contract','unaffectedReason':'developer interface and checks unchanged'})
  self.assertFalse(self.state()['currentAcceptanceValid'])
  with self.assertRaises(Rejected):self.dispatch('b')
  self.accept_plan();self.assertTrue(self.state()['currentAcceptanceValid'])
  b=self.dispatch('b');self.complete(b,'D2-b')
  self.assertTrue(self.op('status')['state']['taskComplete'])
  seq=self.op('status')['state']['stateRevision'];self.assertEqual(self.accept_plan()['status'],'duplicate')
  self.assertEqual(seq,self.op('status')['state']['stateRevision']);self.assertTrue(self.op('status')['state']['taskComplete'])
 def test_stale_report_event_records_actual_old_producer(self):
  a=self.dispatch();self.op('stop',{**a,'summary':'old worker stopped'})
  self.op('dispatch',{'nodeId':'a','workerId':'fresh','retryReason':'replacement'})
  self.op('report',{**a,'reportId':'late','kind':'complete','summary':'late feedback'})
  event=Store(self.root,self.task).journal()[-1]
  self.assertEqual(event['producer']['workerId'],a['workerId']);self.assertEqual(event['producer']['attemptId'],a['attemptId'])
 def test_three_stage_ancestor_loss_blocks_current_completion(self):
  self.task='chain';self.plan['taskId']=self.task
  self.put('src/c.py','test summary')
  self.put('role-cards/c/role-card.md','# c')
  self.put('role-cards/c/boundary.md','# Section 1\n| file | `src/c.py` | owned |')
  self.config['roles']['c']={**self.config['roles']['b'],'card':'role-cards/c/role-card.md','boundary':'role-cards/c/boundary.md','writeFiles':['src/c.py']}
  self.plan['nodes'].append({'nodeId':'c','roleId':'c','operation':'implement','writeSet':['src/c.py'],'readSet':['src/a.py','src/b.py'],'checks':['ok'],'dependsOn':['b']})
  self.initialize(accept=False)
  state=self.op('status')['state']
  self.op('accept-plan',{'stateRevision':state['stateRevision'],'planRevision':1,'criteria':{'path':'docs/criteria.md','version':'C1','sha256':file_hash(self.root,'docs/criteria.md'),'criterionIds':['C1']},'customerApproval':{'source':'fixture operator','reference':'three-stage dependency fixture'},'requiredNodes':['a','b','c'],'independentTests':[{'nodeId':'b','covers':['a']},{'nodeId':'c','covers':['a']}]})
  self.brief()
  a=self.dispatch();self.complete(a);b=self.dispatch('b');self.complete(b,'b-done')
  c=self.dispatch('c');self.complete(c,'c-done')
  self.assertTrue(self.op('status')['state']['taskComplete'])
  unchanged=self.state('b')['currentCandidate'];(self.root/self.state()['checkEvidence']['ok']['path']).unlink()
  self.assertEqual(self.state('b')['currentCandidate'],unchanged)
  self.assertFalse(self.state('c')['currentAcceptanceValid']);self.assertFalse(self.op('status')['state']['taskComplete'])

 def test_legacy_json_final_file_symlink_is_rejected(self):
  for filename in ['plan.json','state.json']:
   with self.subTest(filename=filename):
    task='legacy-'+filename.split('.')[0]
    self.put('docs/scheduling/'+task+'/plan.json','{}')
    self.put('docs/scheduling/'+task+'/state.json','{}')
    with tempfile.TemporaryDirectory() as outside:
     target=Path(outside)/filename;target.write_text('{}')
     path=self.root/'docs/scheduling'/task/filename;path.unlink()
     with linked_path(path,target), self.assertRaisesRegex(Rejected,'Symlink'):
      operate(self.root,task,'status',{})

 def registered_config(self, custom_root='role-cards/a'):
  definitions={}
  for role_id in ['a','b','scheduler','acceptance']:
   role_root='role-cards/'+role_id
   if role_id=='a':role_root=custom_root
   card=role_root+'/role-card.md';boundary=role_root+'/boundary.md'
   if role_id in self.config['roles']:
    original=self.config['roles'][role_id]
    text=(self.root/original['boundary']).read_text()
    self.put(card,'# '+role_id);original.update(card=card,boundary=boundary)
   elif (self.root/boundary).exists():text=(self.root/boundary).read_text()
   else:text='# Section 1\n'
   self.put(card,'# '+role_id)
   required=[role_root+'/'+name for name in ['feature-map.md','memo.md','functional-description.md']]
   api='not-applicable'
   if role_id=='a':
    api='required';required.append(role_root+'/api-spec.md')
   for path in required:text+='\n| file | `'+path+'` | owner work |'
   text+='\n| directory | `'+role_root+'/docs/` | owner history |'
   if role_id=='scheduler':
    text+='\n| file | `.ans/project.json` | approved config |\n| directory | `.ans/runtime/` | runtime |\n| directory | `docs/scheduling/` | Store only |'
   self.put(boundary,text)
   reason='Fixture coordination role has no exported interface'
   if api=='required':reason='Fixture has callable code'
   definitions[role_id]={'card':card,'boundary':boundary,'requiredWorkDocuments':required,'apiSpec':api,'apiSpecReason':reason}
  self.config['roleDefinitions']=definitions
  return definitions

 def fresh_registered_task(self):
  self.task='documents';self.plan['taskId']=self.task
  self.initialize()

 def legacy_check_fixture(self):
  """Model a real hash-only old-format check; never migrate a real task."""
  store=Store(self.root,self.task);bundle=store.load()
  state=bundle['state']['nodes'][0]
  legacy=dict(state['checkEvidence']['ok'])
  legacy.pop('environmentVersion');legacy.pop('environmentSnapshot')
  legacy['environment']=environment(self.root,self.config['roles']['a']['checks']['ok'])
  state['checkEvidence']['ok']=legacy
  state['checkHistory'][-1]=legacy
  store.commit(bundle,'legacy-check-fixture','Explicit isolated old-format fixture')

 def test_preflight_cli_is_read_only_without_task_or_store(self):
  self.registered_config();self.put('.ans/preflight.json',json.dumps(self.config))
  def tree():
   entries={}
   for path in self.root.rglob('*'):
    data=None
    if path.is_file():data=path.read_bytes()
    entries[str(path.relative_to(self.root))]=(path.stat().st_mode,data)
   return entries
  before=tree()
  with patch('task_ops.Store',side_effect=AssertionError('Preflight must not construct Store')):
   result=operate(self.root,None,'preflight-role',{'configPath':'.ans/preflight.json'})
  self.assertTrue(result['permissionsComplete']);self.assertEqual(result['status'],'ok')
  self.assertTrue(all(not document['exists'] and document['permissionGranted'] for role in result['roles'] for document in role['documents']))
  script=Path(__file__).parents[1]/'task_ops.py'
  proc=subprocess.run([sys.executable,str(script),'--root',str(self.root),'preflight-role','--request','-'],input=json.dumps({'configPath':'.ans/preflight.json'}),capture_output=True,text=True)
  self.assertEqual(proc.returncode,0,proc.stdout+proc.stderr)
  self.assertTrue(json.loads(proc.stdout)['permissionsComplete']);self.assertEqual(tree(),before)

 def test_preflight_lists_core_and_work_doc_missing_permissions(self):
  definitions=self.registered_config()
  missing='role-cards/a/memo.md';work='role-cards/a/docs/fix/current.md'
  definitions['a']['requiredWorkDocuments'].append(work)
  text=(self.root/definitions['a']['boundary']).read_text()
  self.put(definitions['a']['boundary'],'\n'.join(line for line in text.splitlines() if '`'+missing+'`' not in line and 'role-cards/a/docs/' not in line))
  result=preflight_role(self.root,self.config)
  self.assertFalse(result['permissionsComplete'])
  issues=next(role['issues'] for role in result['roles'] if role['roleId']=='a')
  self.assertEqual({issue['path'] for issue in issues},{missing,work})
  with self.assertRaisesRegex(Rejected,'preflight'):self.fresh_registered_task()
  self.assertFalse((self.root/'docs/scheduling/documents.md').exists())

 def test_preflight_rejects_missing_required_api_and_applicability(self):
  definitions=self.registered_config()
  definitions['a']['requiredWorkDocuments'].remove('role-cards/a/api-spec.md')
  self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])
  definitions['a']['apiSpec']='not-applicable';definitions['a']['apiSpecReason']=''
  self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])

 def test_registered_custom_root_and_future_document_real_lifecycle(self):
  self.registered_config('团队/库存存储')
  path='团队/库存存储/docs/change/future.md'
  self.config['roles']['a']['writeFiles']=[path];self.plan['nodes'][0]['writeSet']=[path]
  self.config['roles']['a']['checks']['ok']['argv']=[sys.executable,'-c','from pathlib import Path;assert "approved marker" in Path("'+path+'").read_text()']
  self.fresh_registered_task();a=self.dispatch()
  self.put(path,'approved marker')
  self.op('run-check',{**a,'checkId':'ok'})
  self.op('report',{**a,'reportId':'document-done','kind':'complete','summary':'actual document checked','changedPaths':[path]})
  self.op('verify',{'nodeId':'a'});self.assertTrue(self.state()['currentAcceptanceValid'])
  self.assertNotIn(path,self.config['roleDefinitions']['a']['requiredWorkDocuments'])
  self.assertNotIn('role-cards/a',a['card'])

 def test_registered_roots_bindings_and_governance_are_protected(self):
  definitions=self.registered_config()
  good=json.loads(json.dumps(self.config))
  for path in ['role-cards/a/role-card.md','role-cards/a/boundary.md','role-cards/a/boundary.yaml','role-cards/a/changelog.md','role-cards/a/docs/boundary.md','role-cards/b/memo.md','.ans/project.json','docs/scheduling/new.md']:
   with self.subTest(path=path):
    self.config=json.loads(json.dumps(good));self.config['roles']['a']['writeFiles']=[path]
    boundary=self.config['roles']['a']['boundary'];original=(self.root/boundary).read_text()
    self.put(boundary,original+'\n| file | `'+path+'` | wrongly granted |')
    with self.assertRaises(Rejected):roles_valid(self.root,self.config)
    self.put(boundary,original)
  self.config=json.loads(json.dumps(good));self.config['roleDefinitions'].pop('scheduler')
  self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])
  self.config=json.loads(json.dumps(good));self.config['roles']['a']['card']=definitions['b']['card']
  self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])
  self.config=json.loads(json.dumps(good));self.config['roleDefinitions']['a']['boundary']=definitions['b']['boundary']
  self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])

 def test_preflight_checks_all_boundary_scopes_not_selected_write_files(self):
  definitions=self.registered_config()
  other=definitions['b']['boundary'];original=(self.root/other).read_text()
  for path in ['src/a.py','src/','src','common/','test/','role-cards/a/','role-cards/a/docs/','.ans/project.json']:
   with self.subTest(path=path):
    self.put(other,original+'\n| scope | `'+path+'` | not selected for writeFiles |')
    self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])
  self.put(other,original)
  self.assertTrue(preflight_role(self.root,self.config)['permissionsComplete'])

 def test_preflight_protects_custom_nonexecuting_governance_in_common_and_test(self):
  definitions=self.registered_config()
  for role_id,role_root in [('custom-common','src/common/governed'),('custom-test','test/governed')]:
   required=[role_root+'/'+name for name in ['feature-map.md','memo.md','functional-description.md']]
   card=role_root+'/custom-card.txt';boundary=role_root+'/custom-scope.txt'
   self.put(card,'# custom governance')
   self.put(boundary,'# Section 1\n'+'\n'.join('| file | `'+path+'` | work |' for path in required))
   definitions[role_id]={'card':card,'boundary':boundary,'requiredWorkDocuments':required,'apiSpec':'not-applicable','apiSpecReason':'No callable code in this fixture'}
  self.assertTrue(preflight_role(self.root,self.config)['permissionsComplete'])
  original=(self.root/definitions['a']['boundary']).read_text()
  for path in ['src/common/governed/','test/governed/','src/common/governed/custom-card.txt','test/governed/custom-scope.yaml']:
   with self.subTest(path=path):
    self.put(definitions['a']['boundary'],original+'\n| scope | `'+path+'` | not selected |')
    result=preflight_role(self.root,self.config)
    self.assertFalse(result['permissionsComplete'])
    self.assertIn('protected governance',json.dumps(result))
  self.put(definitions['a']['boundary'],original)

 def test_preflight_scope_column_ignores_purpose_and_keeps_scheduler_management(self):
  definitions=self.registered_config()
  path=definitions['b']['boundary'];self.put(path,(self.root/path).read_text()+'\n| file | `.gitignore` | ignores `.ans/runtime/` |')
  self.assertTrue(preflight_role(self.root,self.config)['permissionsComplete'])
  self.config['roles']['a']['writeFiles']=['.ans/runtime/file.txt']
  with self.assertRaises(Rejected):roles_valid(self.root,self.config)

 def test_registered_directory_governance_and_nested_role_roots_rejected(self):
  definitions=self.registered_config()
  self.put('role-cards/a/docs/hidden/changelog.md','governance')
  self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])
  (self.root/'role-cards/a/docs/hidden/changelog.md').unlink()
  definitions['extra']={'card':'role-cards/a/docs/hidden/card.md','boundary':'role-cards/a/docs/hidden/scope.md','requiredWorkDocuments':[],'apiSpec':'not-applicable','apiSpecReason':'fixture'}
  self.put(definitions['extra']['card'],'# extra');self.put(definitions['extra']['boundary'],'# Section 1')
  self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])

 def test_registered_document_canonical_and_symlink_paths_rejected(self):
  definitions=self.registered_config()
  self.put('outside/valid.md','source')
  (self.root/'role-cards/a/docs').mkdir()
  with linked_path(self.root/'role-cards/a/docs/link',self.root/'outside',directory=True):
   for path in ['role-cards/a/docs/../memo.md','role-cards/a/docs//new.md','role-cards/a/docs/link/not-created.md','role-cards/a/docs/*.md']:
    with self.subTest(path=path):
     self.config['roles']['a']['writeFiles']=[path]
     with self.assertRaises(Rejected):roles_valid(self.root,self.config)
   self.config['roles']['a']['writeFiles']=['src/a.py']
   definitions['a']['requiredWorkDocuments'].append('role-cards/a/docs/link/valid.md')
   self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])

 def test_legacy_config_still_rejects_role_documents(self):
  path='role-cards/a/memo.md';self.config['roles']['a']['writeFiles']=[path]
  boundary=self.config['roles']['a']['boundary'];self.put(boundary,(self.root/boundary).read_text()+'\n| file | `'+path+'` | work |')
  with self.assertRaises(Rejected):roles_valid(self.root,self.config)

 def test_v2_other_query_environment_verify_and_dependency_dispatch(self):
  a=self.dispatch();self.op('run-check',{**a,'checkId':'ok'})
  self.op('report',{**a,'reportId':'done','kind':'complete','summary':'done'})
  with patch('os.environ',{**os.environ,'PATH':'/query-only-path','LANG':'query-LANG','NODE_OPTIONS':'query-options'}):
   self.op('verify',{'nodeId':'a'})
   self.assertTrue(self.state()['currentAcceptanceValid']);b=self.dispatch('b')
  self.assertEqual(b['roleId'],'b')

 def test_v2_private_snapshot_and_no_untracked_environment_capture(self):
  self.task='private';self.plan['taskId']=self.task
  self.config['roles']['a']['checks']['ok']['env']={'SYNTHETIC_TRACKED':'private-tracked-marker','PYTHONDONTWRITEBYTECODE':'0'}
  self.initialize();a=self.dispatch()
  # Simulate an existing installation whose snapshot directories were created
  # with default permissions. The next check must restrict both before writing.
  (self.root/'.ans/runtime/check-environments'/self.task).mkdir(parents=True)
  with patch('os.environ',{**os.environ,'SYNTHETIC_UNTRACKED':'private-untracked-marker','NODE_OPTIONS':'private-inherited-marker'}):
   result=self.op('run-check',{**a,'checkId':'ok'})
  evidence=result['evidence'];self.assertEqual(evidence['environmentVersion'],2)
  snapshot=self.root/evidence['environmentSnapshot']['path'];data=json.loads(snapshot.read_bytes())
  self.assertEqual(data['values']['PYTHONDONTWRITEBYTECODE'],'1')
  self.assertEqual(data['values']['SYNTHETIC_TRACKED'],'private-tracked-marker')
  self.assertNotIn('SYNTHETIC_UNTRACKED',data['values'])
  for path in (snapshot,snapshot.parent,snapshot.parent.parent):
   with self.subTest(path=path.name):
    if os.name=='nt':
     dacl=windows_dacl(path)
     if path.is_dir():self.assertTrue(dacl.startswith('D:P'),dacl)
     entries=re.findall(r'\(([^)]+)\)',dacl)
     self.assertCountEqual([entry.split(';')[-1] for entry in entries],['SY','BA','OW'])
     for entry in entries:self.assertRegex(entry,r'^A;[A-Z]*;FA;;;')
    else:
     self.assertEqual(path.stat().st_mode&0o777,0o700 if path.is_dir() else 0o600)
  self.assertNotIn('declaredEnvironment',evidence['environment'])
  public=Store(self.root,self.task).document.read_text(encoding='utf-8')+json.dumps(self.op('status'))
  for marker in ['private-tracked-marker','private-untracked-marker','private-inherited-marker']:self.assertNotIn(marker,public)

 def test_v2_snapshot_missing_or_modified_invalidates_without_legacy_fallback(self):
  a=self.dispatch();self.complete(a)
  reference=self.state()['checkEvidence']['ok']['environmentSnapshot'];path=self.root/reference['path'];original=path.read_bytes()
  path.write_bytes(b'{}')
  self.assertFalse(self.state()['currentAcceptanceValid'])
  path.write_bytes(original);self.assertTrue(self.state()['currentAcceptanceValid'])
  path.unlink();self.assertFalse(self.state()['currentAcceptanceValid'])
  with self.assertRaises(Rejected):self.dispatch('b')

 def test_v2_readset_resource_and_declared_configuration_changes_invalidate(self):
  self.task='resources';self.plan['taskId']=self.task
  path='test/a/approved-resource.txt';self.put(path,'approved resource')
  self.plan['nodes'][0]['readSet']=[path]
  self.config['roles']['a']['checks']['ok']['env']={'DECLARED_MODE':'approved'}
  self.initialize();a=self.dispatch();self.complete(a)
  self.put(path,'changed resource');self.assertFalse(self.state()['currentAcceptanceValid'])
  with self.assertRaises(Rejected):self.dispatch('b')
  self.put(path,'approved resource');self.assertTrue(self.state()['currentAcceptanceValid'])
  self.config['roles']['a']['checks']['ok']['env']['DECLARED_MODE']='changed'
  self.put('.ans/project.json',json.dumps(self.config))
  self.assertFalse(self.op('status')['state']['taskComplete'])
  self.assertIn('configuration changed',self.op('status')['state']['currentValidityReason'])

 def test_v2_executable_symlink_target_and_bytes_are_rechecked(self):
  self.task='executable';self.plan['taskId']=self.task
  original,argv=probe(self.root,self.root/'first','selected')
  other,_=probe(self.root,self.root/'second','selected')
  self.assertEqual(original.read_bytes(),other.read_bytes())
  self.config['roles']['a']['checks']['ok']={'argv':argv,'env':{'PATH':'bin'}}
  with select_probe(self.root,original):
   self.initialize();a=self.dispatch();self.complete(a)
   self.assertEqual(self.state()['checkEvidence']['ok']['environment']['executable'],str(original))
  with select_probe(self.root,other):
   self.assertFalse(self.state()['currentAcceptanceValid'])
  with select_probe(self.root,original):
   self.assertTrue(self.state()['currentAcceptanceValid'])
   original.write_bytes(b'changed');self.assertFalse(self.state()['currentAcceptanceValid'])

 def test_v2_checks_use_single_capture_and_pinned_program(self):
  self.task='capture';self.plan['taskId']=self.task
  selected,argv=probe(self.root,self.root/'bin','captured')
  self.config['roles']['a']['checks']['ok']={'argv':argv,'env':{'PATH':'bin'}}
  self.initialize();a=self.dispatch()
  from task_ops import execution_environment
  with patch('task_ops.execution_environment',wraps=execution_environment) as capture:
   result=self.op('run-check',{**a,'checkId':'ok'})
  self.assertEqual(capture.call_count,1);self.assertEqual(result['evidence']['exitCode'],0)
  self.assertEqual(result['evidence']['environment']['executable'],str(selected))
  self.assertEqual((self.root/result['evidence']['path']).read_text(encoding='ascii'),'captured\n')

 def test_v2_executable_changes_during_check_and_snapshot_write_failure(self):
  self.task='self-change';self.plan['taskId']=self.task
  if os.name=='nt':
   # Windows locks a running image. Make the real child change which executable
   # wins the next PATH lookup while leaving the installed interpreter untouched.
   (self.root/'bin').mkdir()
   python=Path(sys.executable)
   code="from pathlib import Path;import sys;Path('bin',sys.argv[1]).write_bytes(b'changed')"
   check={'argv':[python.name,'-c',code,python.name],'env':{'PATH':os.pathsep.join(['bin',str(python.parent)])}}
  else:
   executable=self.put('bin/mutate','#!/bin/sh\nprintf changed >> "$0"\n');executable.chmod(0o755)
   check={'argv':['bin/mutate']}
  self.config['roles']['a']['checks']['ok']=check
  self.initialize();a=self.dispatch();result=self.op('run-check',{**a,'checkId':'ok'})
  self.assertEqual(result['evidence']['exitCode'],0)
  self.assertEqual(result['status'],'check-failed');self.assertFalse(result['evidence']['environmentUnchanged'])
  with patch('task_ops.atomic',side_effect=OSError('snapshot storage failed')):
   with self.assertRaisesRegex(OSError,'snapshot storage failed'):self.op('run-check',{**a,'checkId':'ok'})
  self.assertEqual(len(self.state()['checkHistory']),1)

 def test_legacy_environment_still_rechecks_query_variables_without_migration(self):
  a=self.dispatch();self.op('run-check',{**a,'checkId':'ok'});self.legacy_check_fixture()
  self.op('report',{**a,'reportId':'old-done','kind':'complete','summary':'legacy fixture'})
  self.op('verify',{'nodeId':'a'});before=Store(self.root,self.task).document.read_bytes()
  with patch('os.environ',{**os.environ,'NODE_OPTIONS':'--new-environment'}):self.assertFalse(self.state()['currentAcceptanceValid'])
  self.assertTrue(self.state()['currentAcceptanceValid']);self.assertEqual(Store(self.root,self.task).document.read_bytes(),before)
  self.assertNotIn('environmentVersion',self.state()['checkEvidence']['ok'])

 def test_unknown_environment_version_or_bad_snapshot_shape_rejected(self):
  from task_ops import check_environment_valid
  a=self.dispatch();result=self.op('run-check',{**a,'checkId':'ok'});evidence=result['evidence']
  bundle=Store(self.root,self.task).load();state=bundle['state']['nodes'][0];check=self.config['roles']['a']['checks']['ok']
  for version in [None,1,3,True]:
   with self.subTest(version=version):
    with self.assertRaisesRegex(Rejected,'version'):check_environment_valid(self.root,bundle,state,'ok',check,{**evidence,'environmentVersion':version})
  path=self.root/evidence['environmentSnapshot']['path'];data=json.loads(path.read_bytes());data['absentKeys'].append('PATH');path.write_text(json.dumps(data),encoding='utf-8')
  bad={**evidence,'environmentSnapshot':{'path':evidence['environmentSnapshot']['path'],'sha256':file_hash(self.root,evidence['environmentSnapshot']['path'])}}
  with self.assertRaisesRegex(Rejected,'keys/absent'):check_environment_valid(self.root,bundle,state,'ok',check,bad)

 def test_preflight_accepts_builtin_skill_references(self):
  definitions=self.registered_config()
  skill=self.root.parent/(self.root.name+'-builtin-skill');shutil.rmtree(skill,ignore_errors=True);(skill/'references').mkdir(parents=True);self.addCleanup(shutil.rmtree,skill,True)
  (skill/'references'/'planning-role.md').write_text('# planning role')
  (skill/'references'/'built-in-boundary.md').write_text('# Section 1\n| file | `docs/planning/` | default scope |')
  definitions['planner']={'kind':'built-in','skillRoot':str(skill),'card':'references/planning-role.md','boundary':'references/built-in-boundary.md','apiSpec':'not-applicable','apiSpecReason':'built-in reference'}
  result=preflight_role(self.root,self.config)
  self.assertTrue(result['permissionsComplete'],result)
  self.assertTrue(next(role for role in result['roles'] if role['roleId']=='planner')['permissionsComplete'])
  definitions['planner']['card']=str(skill/'references/planning-role.md');definitions['planner']['boundary']=str(skill/'references/built-in-boundary.md');definitions['planner'].pop('skillRoot')
  self.assertTrue(preflight_role(self.root,self.config)['permissionsComplete'])
  definitions['planner']['card']='references/missing.md';definitions['planner']['skillRoot']=str(skill)
  self.assertFalse(preflight_role(self.root,self.config)['permissionsComplete'])

 def git(self,*args):
  return subprocess.run(['git','-C',str(self.root),'-c','user.name=ANS Test','-c','user.email=ans-test@example.invalid',*args],text=True,capture_output=True,check=True)

 def test_git_commit_records_metadata_and_rejects_out_of_scope(self):
  self.git('init','-q','-b','main');self.git('add','--all');self.git('commit','-qm','initial')
  a=self.dispatch();self.put('src/a.py','value=3')
  result=operate(self.root,self.task,'git',{**a,'action':'commit','paths':['src/a.py'],'message':'update a'})
  self.assertEqual(result['git']['branch'],'main');self.assertTrue(result['git']['head'])
  self.assertEqual(self.git('log','-1','--pretty=%s').stdout.strip(),'update a')
  with self.assertRaisesRegex(Rejected,'exceed write scope'):
   operate(self.root,self.task,'git',{**a,'action':'commit','paths':['src/b.py'],'message':'bad'})
  with self.assertRaisesRegex(Rejected,'Git metadata'):
   operate(self.root,self.task,'git',{**a,'action':'commit','paths':['.git/index'],'message':'bad'})
  with self.assertRaisesRegex(Rejected,'No changes'):
   operate(self.root,self.task,'git',{**a,'action':'commit','paths':['src/a.py'],'message':'again'})

 def test_git_push_requires_approved_branch(self):
  self.git('init','-q','-b','main');self.git('add','--all');self.git('commit','-qm','initial')
  remote=self.root.parent/(self.root.name+'-remote.git');shutil.rmtree(remote,ignore_errors=True);subprocess.run(['git','init','--bare','-q',str(remote)],check=True);self.addCleanup(shutil.rmtree,remote,True)
  self.git('remote','add','origin',str(remote))
  self.task='gitpush';self.plan['taskId']=self.task;self.config['gitPush']={'remote':'origin','branches':['main']};self.initialize()
  result=operate(self.root,self.task,'git',{'action':'push','schedulerToken':self.scheduler,'branch':'main'})
  self.assertEqual(result['git']['remote'],'origin');self.assertTrue(subprocess.run(['git','--git-dir',str(remote),'rev-parse','main'],text=True,capture_output=True,check=True).stdout.strip())
  with self.assertRaisesRegex(Rejected,'not approved'):
   operate(self.root,self.task,'git',{'action':'push','schedulerToken':self.scheduler,'branch':'other'})

if __name__=='__main__':unittest.main()
