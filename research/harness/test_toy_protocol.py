import io
import json
from types import SimpleNamespace
import unittest
import runner as h
import rehearse_supervision as r


class ProtocolTests(unittest.TestCase):
    def test_real_send_allowlist_has_no_activation_flag(self):
        proc=SimpleNamespace(stdin=io.StringIO())
        for method in ('thread/start','turn/start','account/login/start'):
            with self.assertRaises(h.Refusal):
                r.send_frame(proc,{'id':1,'method':method,'params':{}},real=True)
        self.assertEqual(proc.stdin.getvalue(),'')
        for frame in (r.INITIALIZE,r.INITIALIZED,r.ACCOUNT,r.CONFIG):
            r.send_frame(proc,frame,real=True)
        self.assertEqual(len(proc.stdin.getvalue().splitlines()),4)

    def test_notification_before_response(self):
        event={'method':'item/started','params':{'threadId':'fake-thread'}}
        stream=io.StringIO(json.dumps(dict(event,emittedAtMs=0))+'\n'+json.dumps({'id':2,'result':{'ok':True}})+'\n')
        events=[]
        self.assertEqual(r.response(stream,2,events,('item/started',)),{'ok':True})
        self.assertEqual(events,[event])

    def test_invalid_timestamp_refuses(self):
        for value in (None,True,-1,'0'):
            with self.assertRaises(h.Refusal):r.decode_frame(json.dumps({'emittedAtMs':value}))

    def test_duplicate_json_members_refuse_before_correlation(self):
        for frame in ('{"id":99,"id":2,"result":{}}',
                      '{"id":2,"result":{"turn":{"id":"competing","id":"current"}}}',
                      '{"id":2,"result":{},"result":{}}'):
            with self.subTest(frame=frame),self.assertRaisesRegex(ValueError,'^duplicate_key$'):
                r.response(io.StringIO(frame+'\n'),2,[])

        with self.assertRaisesRegex(ValueError,'^nonfinite_json$'):
            r.decode_frame('{"id":2,"result":{"value":NaN}}')

    def test_response_failures_do_not_replay(self):
        for frame in ('','{broken\n','[]\n','{"id":3,"result":{}}\n',
                      '{"id":2,"error":{}}\n',
                      '{"id":8,"method":"approval","params":{}}\n',
                      '{"method":"unexpected","params":{}}\n'):
            with self.subTest(frame=frame),self.assertRaises(ValueError):
                r.response(io.StringIO(frame),2,[])


if __name__=='__main__':unittest.main()
