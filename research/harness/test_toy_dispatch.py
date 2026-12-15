import copy
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import runner as h
import toy_dispatch as d
from test_toy_controller import example
from test_toy_native_adapter import native


def evidence():
    r=example()
    runtime={'binary':d.BINARY_SHA,'config':d.CONFIG_SHA,'files':{n:'c'*64 for n in d.FILES},
             'proxy_config':'d'*64,'prompt':h.digest(d.adapter.PROMPT.encode()),
             'model':d.adapter.MODEL,'effort':'medium','speed':'default','cap_seconds':60}
    bound=d.binding(runtime);r['pre']['binding']=bound
    return {'kind':'one_resource_bounded_toy','runtime':runtime,'pre':r['pre'],
            'ui':{'source':'owner_settings_usage','observed_at':100,'binding':bound,
                  'matched_account':True,'reload_off':True},
            'qualification':{k:True for k in ('runtime','tool_isolation','controller_route',
                                             'integrations','session_separation','catalog')}}


def start():
    return {'method':'turn/started','params':{'threadId':'fake-thread','turn':{'id':'fake-turn','items':[],'status':'inProgress'}}}

def turn_reply():
    return {'id':2,'result':{'turn':{'id':'fake-turn','items':[],'status':'inProgress'}}}

def frames(events=None):
    return [{'id':0,'result':{'userAgent':'codex/0.154.0'}},
            {'method':'remoteControl/status/changed','params':{'status':'disabled'}},
            {'id':1,'result':{'thread':{'id':'fake-thread'}}},
            turn_reply(),start(),*(native() if events is None else events)]


def transport(values):
    return SimpleNamespace(stdin=io.StringIO(),stdout=io.StringIO(''.join(json.dumps(v)+'\n' for v in values)))


class DispatchTests(unittest.TestCase):
    def test_prospective_instrumented_ceiling(self):
        from toy_controller import fresh as historical
        for percent in (12,15):
            r=evidence()
            for window in r['pre']['windows'].values():window['used_percent']=percent
            d.guard(r,h.digest(h.canonical(r)),100)
            with self.assertRaises(h.Refusal):historical(r['pre'],100,d.binding(r['runtime']))
        for percent in (16,None,float('nan'),True):
            r=evidence()
            r['pre']['windows']['extra']={'used_percent':percent,'resets_at':1000}
            with self.assertRaises(h.Refusal):d.guard(r,h.digest(h.canonical(r)),100)

    def test_exact_startup_warning_once_only(self):
        warning={'method':'configWarning','params':copy.deepcopy(d.BWRAP_WARNING)}
        reply={'id':0,'result':{'ok':True}}
        def read(values,state=None,allow=True):
            return d.startup_response(transport(values).stdout,0,[False] if state is None else state,allow_warning=allow)
        self.assertEqual(read([warning,reply])[0],{'ok':True})
        for changes in ({'summary':'different warning'},{'details':'extra'},{'path':None}):
            bad=copy.deepcopy(warning);bad['params'].update(changes)
            with self.assertRaises(h.Refusal):read([bad,reply])
        with self.assertRaises(h.Refusal):read([warning,warning,reply])
        with self.assertRaises(h.Refusal):read([warning,reply],state=[True])
        with self.assertRaises(h.Refusal):read([warning,reply],allow=False)
        self.assertEqual(d.CONTROLLER_PATH,'/usr/sbin:/usr/bin:/sbin:/bin')

    def test_exact_guard_and_ui(self):
        r=evidence();self.assertEqual(d.guard(r,h.digest(h.canonical(r)),100),d.binding(r['runtime']))
        for section,key,value in [('ui','reload_off',None),('ui','observed_at',69),
                                  ('ui','matched_account',False),('pre','credits',1),
                                  ('pre','windows',{}),('runtime','cap_seconds',61)]:
            bad=copy.deepcopy(r);bad[section][key]=value
            with self.assertRaises(h.Refusal):d.guard(bad,h.digest(h.canonical(bad)),100)
        with self.assertRaises(h.Refusal):d.guard(r,'0'*64,100)

    def test_live_entry_refuses_before_runtime_or_process(self):
        r=evidence()
        with patch.object(d,'runtime_check') as runtime,patch.object(d.h,'bounded_process') as launch:
            with self.assertRaises(h.Refusal):d.dispatch(r,None)
            runtime.assert_not_called();launch.assert_not_called()
        result=subprocess.run([sys.executable,str(Path(d.__file__)),'dispatch'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
        self.assertEqual(json.loads(result.stdout),{'runnable':False,'status':'refused_or_consumed_no_retry'})

    def test_single_submission_and_safe_receipt(self):
        r=evidence();p=transport(frames())
        out=d.protocol(p,r,h.digest(h.canonical(r)),lambda:100)
        sent=[json.loads(x) for x in p.stdin.getvalue().splitlines()]
        self.assertEqual([x['method'] for x in sent],['initialize','initialized','thread/start','turn/start'])
        self.assertEqual(sent[-1]['params'],d.adapter.requests('fake-thread'))
        self.assertEqual(set(out),{'usage','combined_output','stdout','stderr','independent_tool_stream_proof','evidence_policy'})
        self.assertIsNone(out['stderr']);self.assertIsNone(out['stdout'])

    def test_post_observation_after_cleanup_required(self):
        r=evidence();exact=h.digest(h.canonical(r))
        with tempfile.TemporaryDirectory() as tmp,patch.object(d,'ATTEMPT',Path(tmp)),patch.object(d.time,'time',return_value=100):
            outcome={'binding':d.binding(r['runtime']),'finished_at':101,
                     'status':'awaiting_fresh_post_observations'}
            (Path(tmp)/'outcome.json').write_text(json.dumps(outcome))
            with self.assertRaises(h.Refusal):d.finalize(r,exact)
            outcome['finished_at']=99;(Path(tmp)/'outcome.json').write_text(json.dumps(outcome))
            self.assertTrue(d.finalize(r,exact)['toy_receipt_qualified'])
            with self.assertRaises(FileExistsError):d.finalize(r,exact)

    def test_bound_deltas_are_same_emitter_only(self):
        values=frames();events=native()
        def delta(method,identity,text):
            return {'method':method,'params':{'threadId':'fake-thread','turnId':'fake-turn','itemId':identity,'delta':text}}
        values=values[:5]+[events[0],delta('item/commandExecution/outputDelta','tool-one','TELEMETRY_OK'),
                          events[1],delta('item/agentMessage/delta','final-one','DONE'),*events[2:]]
        r=evidence();exact=h.digest(h.canonical(r))
        result=d.protocol(transport(values),r,exact,lambda:100)
        self.assertFalse(result['independent_tool_stream_proof'])
        values[6]['params']['delta']='wrong'
        with self.assertRaises(h.Refusal):d.protocol(transport(values),r,exact,lambda:100)

    def test_lost_malformed_mismatch_and_stale_no_replay(self):
        r=evidence();exact=h.digest(h.canonical(r))
        bad=native();bad[0]['params']['item']['command']='unexpected'
        cases=[frames()[:3],frames(bad),frames()[:3]+[{'id':99,'result':{}}]]
        for values in cases:
            p=transport(values)
            with self.assertRaises((h.Refusal,KeyError)):d.protocol(p,r,exact,lambda:100)
            self.assertLessEqual(p.stdin.getvalue().count('"method": "turn/start"'),1)
        p=transport(frames());ticks=iter([100,100,131])
        with self.assertRaises(h.Refusal):d.protocol(p,r,exact,lambda:next(ticks))
        self.assertNotIn('"method": "turn/start"',p.stdin.getvalue())
        p=transport([]);p.stdout=io.StringIO('{bad\n')
        with self.assertRaises(ValueError):d.protocol(p,r,exact,lambda:100)
        self.assertNotIn('turn/start',p.stdin.getvalue())


if __name__=='__main__':unittest.main()
