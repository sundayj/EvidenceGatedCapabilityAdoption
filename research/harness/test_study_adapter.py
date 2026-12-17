"""Only synthetic subprocesses; never imports or starts a native executable."""
import copy
import io
import json
import os
from pathlib import Path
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
                if (mode,phase) in (('journal_intent','turn_write_intent'),('journal_ack','turn_acknowledged')):raise OSError('fake journal failure')
                append(phase,reason)
            j.append=inject
            result=client_exchange(p,{'kind':'study_fake','deadline':deadline},deadline,j,time.monotonic,exchange_protocol=a.fake_protocol)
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

    @unittest.skipUnless(os.name=='nt' and os.environ.get('EGCA_STUDY_TEST_RELAY')=='1','requires owner-authorized loopback rehearsal')
    def test_fake_subprocess_with_relay(self):
        self.run_cases(True)

    def run_cases(self,relay):
        modes=(*fake.MODES,'missing_usage','bad_usage','regressed_usage','unknown_item','bad_edit','terminal_inventory','duplicate_item','foreign_item','terminal_only')
        for mode in modes:
            with self.subTest(mode=mode),tempfile.TemporaryDirectory(prefix='study-fake-') as tmp:
                root=Path(tmp);pre,post,end,finished=observations();a.observation(pre,end)
                bound=h.digest(h.canonical(pre));reserve(root,bound)
                j=PhaseJournal.create(root/'journal');mark(j,'controller_started');j.close()
                deadline=time.monotonic()+5
                result=h.bounded_process([sys.executable,SELF,'worker',mode,str(deadline),str(int(relay))],root,
                      {k:os.environ[k] for k in ('SystemRoot','WINDIR') if k in os.environ},5,root/'capture')
                if relay:fake.verify_relay_closed(root)
                stdout=(root/'capture'/'stdout.raw').read_bytes();stderr=(root/'capture'/'stderr.raw').read_bytes()+(root/'client-stderr').read_bytes()
                self.assertFalse(stderr)
                j=PhaseJournal.inherited(os.open(root/'journal',os.O_RDWR))
                try:
                    mark(j,'cleanup_started');mark(j,'cleanup_complete');rows=j.records()
                finally:j.close()
                phases=[r['phase'] for r in rows]
                self.assertEqual((root/'submission-count').read_text().splitlines(),['thread'] if mode=='journal_intent' else ['thread','turn'])
                with self.assertRaises((h.Refusal,FileExistsError)):reserve(root,bound)
                self.assertEqual((root/'submission-count').read_text().splitlines().count('turn'),int(mode!='journal_intent'))
                positive=mode in ('response_first','event_first')
                def finalize(**kw):
                    values=dict(pre=pre,post=post,block_end=end,finished_at=finished,deadline=deadline,now=time.monotonic(),result=result,records=rows,stdout=stdout,stderr=stderr,teardown_verified=True);values.update(kw)
                    return a.finalize_synthetic(**values)
                if positive:
                    # Explicit synthetic controller input, not a claim of real relay observation.
                    receipt=finalize();self.assertEqual((receipt['tools'],receipt['tool_failures'],receipt['usage_updates']),(3,1,2))
                    self.assertFalse(receipt['runnable']);self.assertFalse(receipt['provider_admission_known'])
                    bad=copy.deepcopy(post);bad['facts']['quota']['windows']['window-one']['reset_at']+=1
                    for changes in ({'post':bad},{'now':deadline},{'teardown_verified':False},{'stderr':b'x'}, {'records':rows[:-1]},{'result':dict(result,timeout=True)}):
                        with self.assertRaises(h.Refusal):finalize(**changes)
                else:
                    self.assertFalse(stdout)
                    with self.assertRaises(h.Refusal):finalize()
                self.assertEqual(result['timeout'],mode in fake.STALL_MODES)
                self.assertLess(result['elapsed_seconds'],15)
                if mode=='missing':self.assertIn('turn_candidate_observed',phases);self.assertNotIn('turn_acknowledged',phases)
                if mode in ('stdout_held','trailing_frame'):
                    self.assertTrue((root/'direct-exit').exists());self.assertIn('telemetry_validated',phases)
                if mode=='stdout_held':self.assertTrue((root/'stdout-holder-ready').exists())
                if mode=='stall':self.assertTrue((root/'stalled-child-ready').exists())
                self.assertNotIn('fake-turn',(root/'journal').read_text())
                print(json.dumps({'mode':mode,'synthetic_qualified':positive,'timeout':result['timeout'],'relay_closed':True if relay else None,'no_replay':True}),flush=True)


if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='server':
        mode=sys.argv[2];fake.native=lambda:events(mode);fake.server(mode)
    elif len(sys.argv)>1 and sys.argv[1]=='worker':sys.exit(worker(sys.argv[2],float(sys.argv[3]),sys.argv[4]=='1'))
    else:unittest.main()
