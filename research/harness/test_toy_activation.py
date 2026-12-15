"""Synthetic exact-entry rehearsal. Never calls the guest or native client."""
import copy
import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import toy_dispatch as d
from phase_journal import PhaseJournal
from test_toy_dispatch import evidence


class ActivationTests(unittest.TestCase):
    def invoke(self, record, mode='success'):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);attempt=root/'attempt';attempt.mkdir(mode=0o700)
            source=root/'input.json';source.write_text(json.dumps(record))
            exact=d.h.digest(d.h.canonical(record));calls=[]
            def supervised(argv,cwd,env,cap,out):
                self.assertEqual(cap,60)
                self.assertEqual(argv[:4],['unshare','--pid','--fork','--mount-proc'])
                self.assertEqual(env,{'PATH':d.CONTROLLER_PATH})
                calls.append('supervisor');out.mkdir()
                if mode=='timeout':
                    # Real OS process supervision, short synthetic deadline only.
                    result=d.h.bounded_process_original([sys.executable,'-c',
                        'import time; time.sleep(30)'],root,dict(os.environ),.25,root/'watchdog')
                    self.assertTrue(result['timeout'])
                    return result
                def fake_worker(journal):
                    if mode=='pre_start':raise OSError('synthetic pre-start')
                    proc=subprocess.Popen([sys.executable,str(Path(d.__file__).with_name('rehearse_supervision.py')),
                        'server',mode],cwd=root,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                        stderr=subprocess.DEVNULL,text=True,close_fds=True)
                    value=d.client_exchange(proc,record,exact,journal,lambda:100)
                    value.update(status='awaiting_fresh_post_observations',runnable=False)
                    print(json.dumps(value))
                stream=io.StringIO();code=0
                # Same worker entry/journal ownership, with synthetic descriptor and client.
                with patch.object(d.os,'readlink',return_value=str(attempt/'phases.jsonl')),patch.object(d,'_worker',side_effect=fake_worker),patch.object(d.PhaseJournal,'inherited',side_effect=lambda fd:PhaseJournal(os.open(attempt/'phases.jsonl',os.O_RDWR),0)):
                    with contextlib.redirect_stdout(stream):
                        try:d.instrumented_worker()
                        except Exception:code=2
                output=stream.getvalue()
                if mode=='artifact':output='{"status":"awaiting_fresh_post_observations","unexpected":"synthetic"}'
                (out/'stdout.raw').write_text(output)
                return {'timeout':False,'exit_code':code,'elapsed_seconds':.1}
            argv=['toy_dispatch.py','dispatch-instrumented','--evidence',str(source),'--reviewed-exact-run',exact]
            stream=io.StringIO()
            original=d.h.bounded_process
            with patch.object(d,'ATTEMPT',attempt),patch.object(d,'controller_boundary'),patch.object(d,'runtime_check'),patch.object(d.subprocess,'run',return_value=SimpleNamespace(returncode=0,stdout=b'')),patch.object(d.time,'time',return_value=100),patch.object(d.h,'bounded_process_original',original,create=True),patch.object(d.h,'bounded_process',side_effect=supervised),patch.object(sys,'argv',argv),contextlib.redirect_stdout(stream):
                result=d.main()
                reserved=(attempt/'attempt.reserved.json').exists()
                before={p.name:p.read_bytes() for p in attempt.iterdir() if p.is_file()}
                # Repeating the exact CLI cannot reach supervision again.
                again=d.main()
                after={p.name:p.read_bytes() for p in attempt.iterdir() if p.is_file()}
            self.assertEqual(result,2);self.assertEqual(again,2);self.assertEqual(before,after)
            self.assertLessEqual(len(calls),1)
            requests=[json.loads(x) for x in (root/'requests.jsonl').read_text().splitlines()] if (root/'requests.jsonl').exists() else []
            self.assertLessEqual(sum(x['method']=='turn/start' for x in requests),1)
            rows=[json.loads(x) for x in before.get('phases.jsonl',b'').splitlines()]
            return reserved,calls,requests,rows,before,stream.getvalue()

    def test_exact_entry_new_receipts_remain_closed_and_no_replay(self):
        reserved,calls,requests,rows,files,output=self.invoke(evidence())
        self.assertTrue(reserved);self.assertEqual(len(calls),1)
        self.assertEqual(sum(x['method']=='turn/start' for x in requests),1)
        self.assertIn('telemetry_validated',[r['phase'] for r in rows])
        self.assertIn('cleanup_complete',[r['phase'] for r in rows])
        self.assertIn('terminal_completed',[r['phase'] for r in rows])
        self.assertEqual(rows[-1]['reason'],'post_validation')
        self.assertNotIn('outcome.json',files)  # Historical activation inventory is unchanged.
        self.assertNotIn('fake-thread',output)

    def test_failures_and_ambiguity(self):
        for mode in ('pre_start','lost','malformed','mismatch','timeout','artifact'):
            with self.subTest(mode=mode):
                reserved,calls,requests,rows,files,output=self.invoke(evidence(),mode)
                self.assertTrue(reserved);self.assertNotIn('outcome.json',files)
                self.assertIn('cleanup_complete',[r['phase'] for r in rows])
                if mode=='artifact':self.assertEqual(rows[-1]['reason'],'post_validation')
                if mode in ('lost','malformed'):
                    self.assertIn({'lost':'local_eof','malformed':'unexpected_envelope'}[mode],[r['reason'] for r in rows])
                if mode=='pre_start':self.assertEqual(requests,[])

    def test_stale_or_unknown_refuses_before_reservation(self):
        for key,value in (('reload_off',None),('credits',1),('observed_at',69),('windows',{})):
            r=evidence();r['pre'][key]=value
            reserved,calls,requests,rows,files,output=self.invoke(r)
            self.assertFalse(reserved);self.assertEqual(calls,[]);self.assertEqual(files,{})

    def test_receipt_inventory_and_usage_fail_closed(self):
        with self.assertRaises(d.h.Refusal):d.validate_worker_receipt({'status':'awaiting_fresh_post_observations'})
        from test_toy_dispatch import transport, frames
        r=evidence();value=d.protocol(transport(frames()),r,d.h.digest(d.h.canonical(r)),lambda:100)
        value.update(status='awaiting_fresh_post_observations',runnable=False)
        d.validate_worker_receipt(value)
        for field,replacement in (('usage',{}),('runnable',0),('combined_output','wrong'),('stdout','TELEMETRY_OK')):
            bad=copy.deepcopy(value);bad[field]=replacement
            with self.assertRaises(d.h.Refusal):d.validate_worker_receipt(bad)
        bad=copy.deepcopy(value);bad['extra']='synthetic'
        with self.assertRaises(d.h.Refusal):d.validate_worker_receipt(bad)
        with patch.object(d.os,'readlink',return_value='/synthetic/wrong-journal'),patch.object(d,'_journaled_worker') as worker:
            with self.assertRaises(d.h.Refusal):d.instrumented_worker()
            worker.assert_not_called()
        self.assertEqual(d.ATTEMPT.as_posix(),'/controller/toy-attempt-instrumented-01')
        self.assertEqual(d.BASE.as_posix(),'/opt/egca-toy-instrumented')
        route=Path(d.__file__).with_name('toy_route.sh').read_text()
        self.assertNotIn('/controller/toy-attempt/',route)
        self.assertIn('worker-instrumented',route)
        self.assertIn('4<>/controller/toy-attempt-instrumented-01/phases.jsonl',route)


if __name__=='__main__':unittest.main()
