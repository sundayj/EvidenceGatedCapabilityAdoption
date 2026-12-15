import json,tempfile,unittest
from pathlib import Path
from phase_journal import PhaseJournal
from lifecycle_recorder import Recorder
from ack_diagnostics import DiagnosticFailure
import handoff,runner as h

def event(method,status='inProgress',thread='fake-thread'):
    return json.dumps({'method':method,'params':{'threadId':thread,'turn':{'id':'fake-turn','items':[],'status':status}}})
def ack():return json.dumps({'id':2,'result':{'turn':{'id':'fake-turn','items':[],'status':'inProgress'}}})

class LifecycleTests(unittest.TestCase):
    def test_orders_outcomes_and_eof(self):
        for status in ('completed','failed','interrupted'):
            for order in ((ack(),event('turn/started')), (event('turn/started'),ack())):
                with tempfile.TemporaryDirectory() as tmp:
                    j=PhaseJournal.create(Path(tmp)/'journal');r=Recorder('fake-thread','fake-turn',2,j)
                    self.assertTrue(r.eof()['ambiguous_disconnect'])
                    for frame in order:r.feed(frame);self.assertTrue(r.eof()['ambiguous_disconnect'])
                    r.feed(event('turn/completed',status));self.assertEqual(r.eof()['terminal_outcome'],status)
                    self.assertFalse(r.eof()['qualified_success']);j.close()
    def test_refusals_rejection_and_journal(self):
        cases=[['{bad'],[event('turn/started',thread='foreign')],
               [event('turn/started'),event('turn/started')],
               [event('turn/completed','completed')],
               [json.dumps({'method':'item/completed','params':{'text':'turn/completed'}})],
               [ack(),ack()]]
        for frames in cases:
            with tempfile.TemporaryDirectory() as tmp:
                j=PhaseJournal.create(Path(tmp)/'journal');r=Recorder('fake-thread','fake-turn',2,j)
                with self.assertRaises(DiagnosticFailure):
                    for frame in frames:r.feed(frame)
                self.assertTrue(r.eof()['recorder_refused']);j.close()
        with tempfile.TemporaryDirectory() as tmp:
            j=PhaseJournal.create(Path(tmp)/'journal');r=Recorder('fake-thread','fake-turn',2,j)
            r.feed(json.dumps({'id':2,'error':{'code':-1,'message':'PRIVATE'}}))
            self.assertTrue(r.eof()['explicit_rpc_rejection']);self.assertFalse(r.eof()['ambiguous_disconnect'])
            self.assertNotIn('PRIVATE',(Path(tmp)/'journal').read_text());j.close()
        class Broken:
            def append(self,*args):raise OSError('PRIVATE')
        with self.assertRaises(DiagnosticFailure) as caught:Recorder('fake-thread','fake-turn',2,Broken()).feed(ack())
        self.assertEqual(caught.exception.category,'journal_failure')
    def test_oracle_nop_selective_handoff(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);tree=root/'capture/tree';tree.mkdir(parents=True)
            expected={'product.txt':h.digest(b'ORACLE')}
            for name,data in [('nop',None),('wrong',b'WRONG'),('oracle',b'ORACLE')]:
                if data is not None:(tree/'product.txt').write_bytes(data)
                if name=='oracle':self.assertTrue(handoff.transfer(root/'capture',root/name,expected)['verified'])
                else:
                    with self.assertRaises(h.Refusal):handoff.transfer(root/'capture',root/name,expected)
            for name in ('grader','tests','rubric','private-receipt','credentials'):
                canary=tree/(name+'.txt');canary.write_bytes(b'SYNTHETIC_PRIVATE')
                with self.assertRaises(h.Refusal):handoff.transfer(root/'capture',root/('deny-'+name),expected)
                canary.unlink()
            self.assertEqual(set(h.safe_files(root/'oracle')),{'product.txt'})

if __name__=='__main__':unittest.main()
