import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import runner as h
import handoff


class HandoffTests(unittest.TestCase):
    def test_cli_capture_positive_and_negative_receipts(self):
        with tempfile.TemporaryDirectory(dir=h.ROOT.parents[1]/'.harness-local') as tmp:
            root = Path(tmp)
            repo = root/'worker'
            h.stage_r001(repo, root)
            capture = root/'restricted'
            record = h.capture(repo, capture, root)
            expected = record['files']
            receipt = root/'inventory.json'
            receipt.write_bytes(h.canonical(expected))
            def cli(name, code):
                result = subprocess.run([sys.executable, str(h.ROOT/'runner.py'), 'handoff',
                    str(capture), '--inventory', str(receipt), '--output', str(root/name)],
                    capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, code, result.stdout+result.stderr)
                return json.loads(result.stdout)
            result = cli('grader', 0)
            self.assertFalse(result['code_executed'])
            self.assertFalse(result['os_isolation_qualified'])
            self.assertEqual(h.safe_files(root/'grader'), h.safe_files(capture/'tree'))
            self.assertFalse((root/'grader/history.bundle').exists())
            cli('grader', 2)
            app = capture/'tree/app.py'; original = app.read_bytes()
            app.write_bytes(b'corrupt'); cli('corrupt', 2)
            app.unlink(); cli('missing', 2)
            app.write_bytes(original)
            extra = capture/'tree/extra.txt'; extra.write_bytes(b'extra'); cli('extra', 2); extra.unlink()
            invalid = capture/'tree/.git'; invalid.mkdir(); cli('unsupported', 2); invalid.rmdir()
            receipt.write_bytes(b'{"../escape":"' + b'a'*64 + b'"}')
            cli('escape', 2)

    def test_destination_corruption_never_gets_success_receipt(self):
        with tempfile.TemporaryDirectory(dir=h.ROOT.parents[1]/'.harness-local') as tmp:
            root=Path(tmp); (root/'source/tree').mkdir(parents=True)
            (root/'source/tree/product.txt').write_bytes(b'static')
            original=h.review_bundle
            def corrupt(*args, **kwargs):
                original(*args, **kwargs)
                (Path(args[1])/'product.txt').write_bytes(b'changed in transit')
            with patch.object(h, 'review_bundle', corrupt):
                with self.assertRaises(h.Refusal):
                    handoff.transfer(root/'source',root/'grader',{'product.txt':h.digest(b'static')})


if __name__ == '__main__':
    unittest.main()
