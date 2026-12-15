import json,tempfile,unittest,subprocess,sys
from pathlib import Path
from phase_journal import PhaseJournal
from lifecycle_recorder import PendingRecorder
from test_lifecycle_recorder import event,ack
from ack_diagnostics import DiagnosticFailure

class PendingTests(unittest.TestCase):
    def test_pipe_orders_failure_disconnect(self):
        sequences=[[],[event('turn/started')],[ack()],[ack(),event('turn/started')],
                   [event('turn/started'),ack(),event('turn/completed','failed')],
                   [event('turn/started'),event('turn/completed','completed'),ack()]]
        for frames in sequences:
            with tempfile.TemporaryDirectory() as tmp:
                j=PhaseJournal.create(Path(tmp)/'journal');r=PendingRecorder('fake-thread',2,j)
                # Fixed Python emitter, no app-server or model; real OS pipe and EOF.
                p=subprocess.run([sys.executable,'-c','import sys; sys.stdout.write(sys.stdin.read())'],
                    input='\n'.join(frames),capture_output=True,text=True,timeout=3)
                self.assertEqual(p.returncode,0)
                for line in p.stdout.splitlines():r.feed(line)
                out=r.finish();self.assertEqual(out['request_bound'],ack() in frames)
                if ack() not in frames:self.assertIsNone(out['terminal_outcome'])
                self.assertFalse(out['provider_admission_known']);j.close()
    def test_rejection_and_journal_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=PhaseJournal.create(Path(tmp)/'journal');r=PendingRecorder('fake-thread',2,j)
            r.feed(event('turn/started'))
            r.feed(json.dumps({'id':2,'error':{'code':-1,'message':'PRIVATE'}}))
            out=r.finish();self.assertTrue(out['explicit_rpc_rejection']);self.assertFalse(out['request_bound'])
            self.assertNotIn('PRIVATE',(Path(tmp)/'journal').read_text());j.close()
        class Broken:
            def append(self,*args):raise OSError('PRIVATE')
        r=PendingRecorder('fake-thread',2,Broken())
        with self.assertRaises(DiagnosticFailure):r.feed(ack())
        self.assertFalse(r.finish()['request_bound'])

    def test_conflicts_and_stops(self):
        bad=ack().replace('fake-turn','competing')
        for frames in ([event('turn/started'),bad],[event('turn/started')]*2,
                       [event('turn/completed','completed')],[event('turn/started',thread='foreign')],
                       [ack(),ack()],['{bad']):
            with tempfile.TemporaryDirectory() as tmp:
                j=PhaseJournal.create(Path(tmp)/'journal');r=PendingRecorder('fake-thread',2,j)
                with self.assertRaises(Exception):
                    for line in frames:r.feed(line)
                self.assertFalse(r.finish()['request_bound']);j.close()
        for reason in ('timeout','transport_death'):
            with tempfile.TemporaryDirectory() as tmp:
                j=PhaseJournal.create(Path(tmp)/'journal');r=PendingRecorder('fake-thread',2,j)
                r.feed(event('turn/started'));out=r.finish(reason)
                self.assertTrue(out['candidate_observed_on_thread']);self.assertFalse(out['request_bound'])
                with self.assertRaises(DiagnosticFailure):r.feed(ack())
                j.close()

if __name__=='__main__':unittest.main()
