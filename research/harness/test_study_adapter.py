"""Only synthetic subprocesses; never imports or starts a native executable."""
import copy
import io
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
import tempfile
import time
import unittest

import rehearse_lifecycle as fake
import runner as h
import study_adapter as a
from phase_journal import PhaseJournal, mark
from test_preflight import example
from test_toy_native_adapter import native
from toy_controller import reserve
from toy_dispatch import client_exchange

SELF=str(Path(__file__).resolve())
STUDY_MODES=(*fake.MODES,'missing_usage','bad_usage','regressed_usage','unknown_item','bad_edit',
             'terminal_inventory','duplicate_item','foreign_item','terminal_only')
HISTORY_MODES=('history_response_first','history_event_first','history_not_loaded','history_bad_start',
               'history_missing_turn_ack','history_lost_reply','history_wrong_rpc','history_extra_turn',
               'history_changed_item','history_trailing','history_stall','history_journal_intent','history_journal_ack')
HISTORY_POSITIVE=HISTORY_MODES[:3]


def history_server(mode):
    """Reuse the existing fake server, then handle one bounded history request."""
    snapshot={'id':'fake-thread','ephemeral':False,'historyMode':'paginated','turns':[]}
    if mode=='history_bad_start':snapshot['historyMode']='legacy'
    frames=events('response_first');turn=frames[-1]['params']['turn']
    full=dict(copy.deepcopy(turn),itemsView='full',startedAt=100,completedAt=101,durationMs=1000)
    view='notLoaded' if mode=='history_not_loaded' else 'summary'
    turn.update(itemsView=view,items=full['items'][-1:] if view=='summary' else [],
                startedAt=100,completedAt=101,durationMs=1000)
    fake.native=lambda:frames
    base='event_first' if mode=='history_event_first' else 'missing' if mode=='history_missing_turn_ack' else 'response_first'
    fake.server(base,thread_snapshot=snapshot)
    if mode in ('history_bad_start','history_missing_turn_ack'):return
    line=sys.stdin.readline(4097)
    if not line:return
    assert json.loads(line)=={'id':3,'method':'thread/turns/list','params':{
        'threadId':'fake-thread','limit':2,'sortDirection':'asc','itemsView':'full'}}
    with open('submission-count','a') as f:f.write('history\n')
    if mode=='history_lost_reply':return
    if mode=='history_stall':time.sleep(30);return
    page={'data':[full],'nextCursor':None,'backwardsCursor':'opaque'}
    if mode=='history_extra_turn':page['data'].append(copy.deepcopy(full))
    if mode=='history_changed_item':full['items'][0]['command']='changed'
    print(json.dumps({'id':2 if mode=='history_wrong_rpc' else 3,'result':page}),flush=True)
    if mode=='history_trailing':print(json.dumps({'id':3,'result':page}),flush=True)


def require_linux_boundary():
    if sys.platform!='linux' or os.geteuid()!=0 or socket.if_nameindex()!=[(1,'lo')]:
        raise h.Refusal('requires_root_outer_offline_network_namespace')


def linux_survivors_absent():
    # Both scripts are unique to the exact private stage, not a global Python scan.
    for script,actions in ((SELF,'worker|server'),(fake.SELF,'inert-relay|stdout-holder')):
        result=subprocess.run(['/usr/bin/pgrep','-f',re.escape(script)+r' ('+actions+r')( |$)'],
                              capture_output=True,timeout=5)
        if result.returncode!=1 or result.stdout or result.stderr:
            raise h.Refusal('fake_process_survived_or_inventory_failed')


def events(mode):
    e=native()
    # Remove marker semantics entirely, including from the synthetic inventory.
    e[0]['params']['item']['command']='synthetic first'
    e[1]['params']['item'].update(command='synthetic first',aggregatedOutput='synthetic output')
    e[2]['params']['item']['text']='synthetic completion'
    e[-1]['params']['turn']['items'][1]=e[2]['params']['item']
    # More than one command; a real nonzero tool result is study data, not a transport failure.
    second=copy.deepcopy(e[:2]);second[0]['params']['item'].update(id='tool-two',command='synthetic second')
    second[1]['params']['item'].update(id='tool-two',command='synthetic second',exitCode=1,aggregatedOutput='synthetic failure')
    edit={'id':'file-one','type':'fileChange','status':'completed','changes':[{'path':'/work/result.txt','kind':{'type':'add'},'diff':'synthetic diff'}]}
    file_event=dict(e[2],params=dict(e[2]['params'],item=edit))
    e[-1]['params']['turn']['items'][1:1]=[second[1]['params']['item'],edit]
    e[2:2]=[*second,file_event]
    update=copy.deepcopy(e[-2]);u=update['params']['tokenUsage'];u['total']={k:v*2 for k,v in u['total'].items()}
    e.insert(-1,update)
    if mode=='missing_usage':e=[x for x in e if x['method']!='thread/tokenUsage/updated']
    if mode=='bad_usage':e[-2]['params']['tokenUsage']['total']['reasoningOutputTokens']=-1
    if mode=='regressed_usage':e[-2]['params']['tokenUsage']['total']['cachedInputTokens']=0; e[-2]['params']['tokenUsage']['last']['cachedInputTokens']=0
    if mode=='unknown_item':e[0]['params']['item']['type']='unknown'
    if mode=='bad_edit':edit['changes'][0]['path']='/outside/secret'
    if mode=='terminal_inventory':e[-1]['params']['turn']['items'].pop()
    if mode=='duplicate_item':e.insert(2,copy.deepcopy(e[1]))
    if mode=='foreign_item':e[1]['params']['turnId']='wrong'
    if mode=='terminal_only':e=e[-1:]
    return e


def worker(mode,deadline,relay):
    if sys.platform=='linux':
        require_linux_boundary()
        import resource
        if resource.getrlimit(resource.RLIMIT_FSIZE)!=(a.BYTE_LIMIT,a.BYTE_LIMIT):
            raise h.Refusal('capture_limit_unverified')
    root=Path.cwd();j=PhaseJournal.inherited(os.open(root/'journal',os.O_RDWR))
    try:
        mark(j,'worker_entered')
        if relay:fake.start_relay()
        with (root/'client-stderr').open('wb') as err:
            p=subprocess.Popen([sys.executable,SELF,'server',mode],stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                               stderr=err,close_fds=True)
            original_wait=p.wait
            def observed_wait(*args,**kwargs):
                code=original_wait(*args,**kwargs)
                if code==0:(root/'direct-exit').write_text('clean')
                return code
            p.wait=observed_wait
            append=j.append
            def inject(phase,reason='none'):
                if (mode,phase) in (('journal_intent','turn_write_intent'),('journal_ack','turn_acknowledged'),
                                    ('history_journal_intent','history_write_intent'),('history_journal_ack','history_reconciled')):raise OSError('fake journal failure')
                append(phase,reason)
            j.append=inject
            result=client_exchange(p,{'kind':'study_history_fake' if mode in HISTORY_MODES else 'study_fake','deadline':deadline},deadline,j,time.monotonic,exchange_protocol=a.fake_protocol)
            a.require(time.monotonic()<deadline,'late_worker')
            print(json.dumps(result),flush=True)
        return 0
    except Exception:
        return 4  # Never echo raw exceptions or payloads.
    finally:j.close()


def observations():
    pre=example();pre['policy'].update(max_age_seconds=30,billing_policy='zero_credit_observation_v1')
    pre['facts']['billing'].update(paid_fallback='unavailable_unverified',routing='chatgpt_only_no_api',credits_changed=False,included_allowance_verified=True)
    end=pre['now']+3600
    for w in pre['facts']['quota']['windows'].values():w['reset_at']=end+100
    post=copy.deepcopy(pre);post['now']+=2
    for f in post['facts'].values():f['observed_at']=post['now']
    return pre,post,end,pre['now']+1


class StudyTests(unittest.TestCase):
    def test_linux_boundary_and_inventory_fail_closed(self):
        from unittest.mock import patch
        from types import SimpleNamespace
        with patch.object(sys,'platform','linux'),patch.object(os,'geteuid',return_value=0,create=True), \
                patch.object(socket,'if_nameindex',return_value=[(1,'lo')]):
            require_linux_boundary()
            with patch.object(os,'geteuid',return_value=1000):
                with self.assertRaises(h.Refusal):require_linux_boundary()
            with patch.object(socket,'if_nameindex',return_value=[(1,'lo'),(2,'eth0')]):
                with self.assertRaises(h.Refusal):require_linux_boundary()
        absent=SimpleNamespace(returncode=1,stdout=b'',stderr=b'')
        with patch.object(subprocess,'run',return_value=absent) as run:
            linux_survivors_absent()
            self.assertEqual(run.call_count,2)
            self.assertIn(re.escape(SELF),run.call_args_list[0].args[0][-1])
            self.assertIn(re.escape(fake.SELF),run.call_args_list[1].args[0][-1])
        for bad in (SimpleNamespace(returncode=0,stdout=b'123',stderr=b''),
                    SimpleNamespace(returncode=2,stdout=b'',stderr=b'failed'),
                    SimpleNamespace(returncode=1,stdout=b'',stderr=b'warning')):
            with patch.object(subprocess,'run',side_effect=(absent,bad)):
                with self.assertRaises(h.Refusal):linux_survivors_absent()

    def test_observation_refusals(self):
        pre,post,end,finished=observations()
        self.assertTrue(a.observation(pre,end))
        for change in ('expired','stale','unit','missing','credit','age'):
            b=copy.deepcopy(pre);w=b['facts']['quota']['windows']['window-one']
            if change=='expired':w['reset_at']=end
            if change=='stale':b['facts']['quota']['observed_at']-=31
            if change=='unit':w['metric']='remaining_tokens'
            if change=='missing':del b['facts']['quota']['windows']['window-two']
            if change=='credit':b['facts']['billing']['spendable_credits']=1
            if change=='age':b['policy']['max_age_seconds']=31
            with self.subTest(change=change),self.assertRaises(h.Refusal):a.observation(b,end)

    def test_frame_bounds_and_startup(self):
        from types import SimpleNamespace
        for line in ('x'*(a.FRAME_LIMIT+1)+'\n','{"id":0,"id":0}\n','{}','{"method":"configWarning","params":{}}\n'):
            w=a.Wire(SimpleNamespace(stdout=io.BytesIO(line.encode())),10,lambda:0)
            with self.assertRaises((h.Refusal,ValueError)):w.response(0)
        for budget in ('size','count'):
            w=a.Wire(SimpleNamespace(stdout=io.BytesIO(b'{}\n')),10,lambda:0)
            if budget=='size':w.size=a.BYTE_LIMIT
            else:w.count=a.FRAME_COUNT
            with self.assertRaises(h.Refusal):w.read()
        w=a.Wire(SimpleNamespace(stdout=io.BytesIO(b'{}\n')),0,lambda:0)
        with self.assertRaises(h.Refusal):w.read()

    @unittest.skipUnless(os.name=='nt','new real-process qualification is Windows-only; Linux remains unverified')
    def test_fake_subprocess_cases(self):
        self.run_cases(False)

    @unittest.skipUnless(os.name=='nt','Linux requires isolated owner rehearsal')
    def test_history_subprocess_cases(self):
        self.run_cases(False,modes=HISTORY_MODES)

    @unittest.skipUnless(os.name=='nt' and os.environ.get('EGCA_STUDY_TEST_RELAY')=='1','requires owner-authorized loopback rehearsal')
    def test_fake_subprocess_with_relay(self):
        self.run_cases(True)

    def run_cases(self,relay,*,linux=False,modes=STUDY_MODES):
        if linux:
            require_linux_boundary()
            self.assertTrue(relay)
        for mode in modes:
            with self.subTest(mode=mode),tempfile.TemporaryDirectory(prefix='study-fake-') as tmp:
                root=Path(tmp);pre,post,end,finished=observations();a.observation(pre,end)
                bound=h.digest(h.canonical(pre));reserve(root,bound)
                j=PhaseJournal.create(root/'journal');mark(j,'controller_started');j.close()
                deadline=time.monotonic()+5
                argv=[sys.executable,SELF,'worker',mode,str(deadline),str(int(relay))]
                env={k:os.environ[k] for k in ('SystemRoot','WINDIR') if k in os.environ}
                if linux:
                    argv=['/usr/bin/unshare','--net','--pid','--fork','--mount-proc',*argv]
                    env={'PATH':'/usr/bin:/bin','PYTHONDONTWRITEBYTECODE':'1'}
                result=h.bounded_process(argv,root,env,5,root/'capture',deadline=deadline,
                                         capture_limit=a.BYTE_LIMIT if linux else None)
                if relay:fake.verify_relay_closed(root)
                if linux:linux_survivors_absent()
                stdout=(root/'capture'/'stdout.raw').read_bytes();stderr=(root/'capture'/'stderr.raw').read_bytes()
                self.assertFalse((root/'client-stderr').read_bytes())
                if linux:fake.verify_linux_supervisor_stderr(result,stderr)
                else:self.assertFalse(stderr)
                j=PhaseJournal.inherited(os.open(root/'journal',os.O_RDWR))
                try:
                    mark(j,'cleanup_started');mark(j,'cleanup_complete');rows=j.records()
                finally:j.close()
                phases=[r['phase'] for r in rows]
                history=mode in HISTORY_MODES
                no_turn=mode in ('journal_intent','history_bad_start')
                no_read=mode in ('history_bad_start','history_missing_turn_ack','history_journal_intent')
                submissions=['thread'] if no_turn else ['thread','turn']
                if history and not no_read:submissions.append('history')
                self.assertEqual((root/'submission-count').read_text().splitlines(),submissions)
                with self.assertRaises((h.Refusal,FileExistsError)):reserve(root,bound)
                self.assertEqual((root/'submission-count').read_text().splitlines().count('turn'),int(not no_turn))
                positive=mode in ('response_first','event_first',*HISTORY_POSITIVE)
                def finalize(**kw):
                    values=dict(pre=pre,post=post,block_end=end,finished_at=finished,deadline=deadline,now=time.monotonic(),result=result,records=rows,stdout=stdout,stderr=stderr,teardown_verified=True,history=history);values.update(kw)
                    return a.finalize_synthetic(**values)
                if positive:
                    # Explicit synthetic controller input, not a claim of real relay observation.
                    receipt=finalize();self.assertEqual((receipt['tools'],receipt['tool_failures'],receipt['usage_updates']),(3,1,2))
                    self.assertFalse(receipt['runnable']);self.assertFalse(receipt['provider_admission_known'])
                    with self.assertRaises(h.Refusal):finalize(history=not history)
                    bad=copy.deepcopy(post);bad['facts']['quota']['windows']['window-one']['reset_at']+=1
                    for changes in ({'post':bad},{'now':deadline},{'teardown_verified':False},{'stderr':b'x'}, {'records':rows[:-1]},{'result':dict(result,timeout=True)}):
                        with self.assertRaises(h.Refusal):finalize(**changes)
                else:
                    self.assertFalse(stdout)
                    with self.assertRaises(h.Refusal):finalize()
                self.assertEqual(result['timeout'],mode in (*fake.STALL_MODES,'history_stall'))
                if not result['timeout']:self.assertEqual(result['exit_code'],0 if positive else 4)
                self.assertLess(result['elapsed_seconds'],15)
                if mode=='missing':self.assertIn('turn_candidate_observed',phases);self.assertNotIn('turn_acknowledged',phases)
                if mode in ('stdout_held','trailing_frame'):
                    self.assertTrue((root/'direct-exit').exists());self.assertIn('telemetry_validated',phases)
                if mode=='stdout_held':self.assertTrue((root/'stdout-holder-ready').exists())
                if mode=='stall':self.assertTrue((root/'stalled-child-ready').exists())
                if history:
                    self.assertEqual('history_reconciled' in phases,positive or mode=='history_trailing')
                    self.assertEqual('history_write_intent' in phases,not no_read)
                    if mode=='history_missing_turn_ack':self.assertNotIn('turn_acknowledged',phases)
                self.assertNotIn('fake-turn',(root/'journal').read_text())
                print(json.dumps({'mode':mode,'synthetic_qualified':positive,'timeout':result['timeout'],
                                  'relay_closed':True if relay else None,'fake_processes_absent':True if linux else None,
                                  'no_replay':True,'provider_route_used':False,'runnable':False}),flush=True)


if __name__=='__main__':
    if sys.argv[1:]==['check-linux']:
        StudyTests().run_cases(True,linux=True)
    elif sys.argv[1:]==['check-all-linux']:
        StudyTests().run_cases(True,linux=True,modes=(*STUDY_MODES,*HISTORY_MODES))
    elif len(sys.argv)>1 and sys.argv[1]=='server':
        mode=sys.argv[2]
        if mode in HISTORY_MODES:history_server(mode)
        else:fake.native=lambda:events(mode);fake.server(mode)
    elif len(sys.argv)>1 and sys.argv[1]=='worker':sys.exit(worker(sys.argv[2],float(sys.argv[3]),sys.argv[4]=='1'))
    else:unittest.main()
