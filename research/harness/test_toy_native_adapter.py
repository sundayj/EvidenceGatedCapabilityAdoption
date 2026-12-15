import copy
import tempfile
import unittest
import runner as h
import toy_native_adapter as a
from test_toy_controller import example


def native():
    command={'type':'commandExecution','id':'tool-one','command':'printf TELEMETRY_OK',
             'cwd':'/work','commandActions':[],'status':'inProgress'}
    end=dict(command,status='completed',exitCode=0,aggregatedOutput='TELEMETRY_OK')
    usage={'inputTokens':10,'outputTokens':2,'cachedInputTokens':3,'reasoningOutputTokens':0,'totalTokens':12}
    def item(m,i):return {'method':m,'params':{'threadId':'fake-thread','turnId':'fake-turn','item':i}}
    return [item('item/started',command),item('item/completed',end),
        item('item/completed',{'type':'agentMessage','id':'final-one','text':'DONE'}),
        {'method':'thread/tokenUsage/updated','params':{'threadId':'fake-thread','turnId':'fake-turn','tokenUsage':{'last':usage,'total':usage}}},
        {'method':'turn/completed','params':{'threadId':'fake-thread','turn':{'id':'fake-turn','status':'completed','error':None,'items':[end,{'type':'agentMessage','id':'final-one','text':'DONE'}]}}}]


class NativeTests(unittest.TestCase):
    def run_fake(self,tmp,transport,record=None,receipt=None):
        r=record or example()
        receipt=receipt or {'events_sha256':h.digest(h.canonical(transport.events)),'stdout':'TELEMETRY_OK','stderr':'','tool_id':'tool-one'}
        return a.review_attempt(transport,tmp,r['binding'],r['pre'],r['post'],r['now'],r['end'],receipt)

    def test_one_request_and_immutable_reservation(self):
        with tempfile.TemporaryDirectory() as tmp:
            t=a.FakeTransport(native());self.assertFalse(self.run_fake(tmp,t)['runnable'])
            self.assertEqual([x[0] for x in t.sent],['thread/start','turn/start'])
            self.assertEqual(t.sent[1][1]['input'][0]['text'],a.PROMPT)
            self.assertEqual(t.sent[1][1]['serviceTierForTurn'],'default')
            again=a.FakeTransport(native())
            with self.assertRaises(h.Refusal):self.run_fake(tmp,again)
            self.assertEqual(again.sent,[])

    def test_lost_response_never_replays_and_cleans(self):
        for failure in ['thread/start','turn/start']:
            with tempfile.TemporaryDirectory() as tmp:
                t=a.FakeTransport(native(),failure)
                with self.assertRaises(h.Refusal):self.run_fake(tmp,t)
                self.assertLessEqual(sum(m=='turn/start' for m,_ in t.sent),1)
                self.assertTrue(t.tree_closed and t.relay_closed)
                with self.assertRaises(h.Refusal):self.run_fake(tmp,a.FakeTransport(native()))

    def test_unknown_stale_billing_refuses_before_submission(self):
        for key,value in [('reload_off',None),('observed_at',0),('credits',1),('owner_match',False)]:
            with tempfile.TemporaryDirectory() as tmp:
                r=example();r['pre'][key]=value;t=a.FakeTransport(native())
                with self.assertRaises(h.Refusal):self.run_fake(tmp,t,r)
                self.assertEqual(t.sent,[]);self.assertTrue(t.tree_closed and t.relay_closed)

    def test_mismatches_and_timeout_cleanup(self):
        cases=[]
        for index,key,value in [(0,'threadId','wrong'),(1,'turnId','wrong')]:
            events=native();events[index]['params'][key]=value;cases.append(events)
        events=native();events[1]['params']['item']['aggregatedOutput']='other';cases.append(events)
        events=native();events[0]['params']['item']['command']='printf OTHER';cases.append(events)
        events=native();events[3]['params']['tokenUsage']['last']['inputTokens']=None;cases.append(events)
        cases.extend([native()[:-1],native()+[native()[0]]])
        for events in cases:
            with tempfile.TemporaryDirectory() as tmp:
                t=a.FakeTransport(events)
                with self.assertRaises(h.Refusal):self.run_fake(tmp,t)
                self.assertTrue(t.tree_closed and t.relay_closed)
        with tempfile.TemporaryDirectory() as tmp:
            r=example();r['end']=160;t=a.FakeTransport(native())
            with self.assertRaises(h.Refusal):self.run_fake(tmp,t,r)
            self.assertTrue(t.tree_closed and t.relay_closed)

    def test_independent_stream_proof_and_live_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            t=a.FakeTransport(native())
            with self.assertRaises(h.Refusal):self.run_fake(tmp,t,receipt={'stderr':None})
        with self.assertRaises(h.Refusal):a.dispatch_live(runnable=True)
        with self.assertRaises(h.Refusal):a.review_attempt(object(),None,None,None,None,None,None,None)

    def test_approved_toy_evidence_does_not_enable_dispatch(self):
        with self.assertRaises(h.Refusal):a.validate_combined_proposal(native(),'fake-thread','fake-turn')
        result=a.validate_combined_proposal(native(),'fake-thread','fake-turn',synthetic_opt_in=True)
        self.assertIsNone(result['stdout']);self.assertIsNone(result['stderr'])
        self.assertTrue(result['evidence_policy_approved'])
        self.assertFalse(result['approved'] or result['runnable'] or result['independent_tool_stream_proof'])
        for index,key,value in [(0,'command','other'),(1,'exitCode',1),
                                (1,'aggregatedOutput','other'),(2,'text','other')]:
            events=native();events[index]['params']['item'][key]=value
            with self.assertRaises(h.Refusal):a.validate_combined_proposal(events,'fake-thread','fake-turn',synthetic_opt_in=True)
        events=native();events.pop(3)
        with self.assertRaises(h.Refusal):a.validate_combined_proposal(events,'fake-thread','fake-turn',synthetic_opt_in=True)
        with self.assertRaises(h.Refusal):a.validate(native(),'fake-thread','fake-turn',None)


if __name__=='__main__':unittest.main()
