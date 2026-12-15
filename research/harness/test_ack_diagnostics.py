import io,json,unittest
from ack_diagnostics import read_ack,journal_step,receipt,DiagnosticFailure

class AckTests(unittest.TestCase):
    def test_categories_and_no_raw_values(self):
        cases=[('', 'local_eof'),
          (json.dumps({'id':2,'error':{'message':'PRIVATE','code':-1}}),'rpc_error'),
          (json.dumps({'method':'PRIVATE','params':{}}),'unexpected_notification'),
          ('{PRIVATE','unexpected_envelope'),
          ('{"id":9,"id":2,"error":{"message":"PRIVATE","code":-1}}','unexpected_envelope'),
          (json.dumps({'id':9,'result':{}}),'unexpected_envelope'),
          (json.dumps({'id':2,'result':{'turn':{}}}),'invalid_result_shape')]
        for frame,category in cases:
            with self.subTest(category=category),self.assertRaises(DiagnosticFailure) as caught:
                read_ack(io.StringIO(frame),2,'turn')
            self.assertEqual(receipt(caught.exception),{'category':category,'provider_admission_known':False})
            self.assertNotIn('PRIVATE',str(caught.exception))
    def test_success_and_journal_failure(self):
        for kind in ('thread','turn'):
            value={kind:{'id':'synthetic'}}
            self.assertEqual(read_ack(io.StringIO(json.dumps({'id':2,'result':value})),2,kind),value)
        def broken():raise OSError('PRIVATE')
        with self.assertRaises(DiagnosticFailure) as caught:journal_step(broken)
        self.assertEqual(caught.exception.category,'journal_failure')
        self.assertNotIn('PRIVATE',str(caught.exception))

if __name__=='__main__':unittest.main()
