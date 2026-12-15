import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import toy_dispatch as d
from phase_journal import PhaseJournal, MAX_RECORDS, MAX_BYTES
from test_toy_dispatch import evidence, frames, transport


class KeptStream(io.StringIO):
    def close(self):pass


class FakeClient:
    def __init__(self, values, exit_code=0, cleanup_fails=False):
        self.stdin=KeptStream()
        self.stdout=transport(values).stdout
        self.code=None
        self.exit_code=exit_code
        self.cleanup_fails=cleanup_fails
        self.killed=False
    def wait(self,timeout=None):
        self.code=self.exit_code
        return self.code
    def poll(self):return self.code
    def kill(self):
        if self.cleanup_fails:raise OSError('private diagnostic must not be recorded')
        self.killed=True;self.code=-1


class JournalTests(unittest.TestCase):
    def test_pre_start_refusal_without_send(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'journal';j=PhaseJournal.create(path)
            with patch.object(d,'_worker',side_effect=OSError('private diagnostic')):
                with self.assertRaises(OSError):d._journaled_worker(j)
            rows=[json.loads(x) for x in path.read_text().splitlines()]
            self.assertEqual([r['phase'] for r in rows],['worker_entered','refused'])
            self.assertEqual(rows[-1]['reason'],'pre_start')
            self.assertNotIn('private',path.read_text())

    def test_fake_failure_boundaries_and_cleanup(self):
        unsupported=frames();unsupported.insert(4,{'method':'unknown/private','params':{}})
        cases=[('lost',frames()[:3],0,'local_eof'),
               ('unsupported',unsupported,0,'telemetry'),
               ('post_validation',frames(),1,'post_validation')]
        for name,values,exit_code,reason in cases:
            with self.subTest(name=name),tempfile.TemporaryDirectory() as tmp:
                j=PhaseJournal.create(Path(tmp)/'journal');proc=FakeClient(values,exit_code)
                r=evidence()
                try:
                    with self.assertRaises(d.h.Refusal):
                        d.client_exchange(proc,r,d.h.digest(d.h.canonical(r)),j,lambda:100)
                    rows=j.records();phases=[x['phase'] for x in rows]
                    self.assertEqual(next(x['reason'] for x in rows if x['phase']=='refused'),reason)
                    self.assertEqual(proc.stdin.getvalue().count('"method": "turn/start"'),1)
                    self.assertEqual(phases[-2:],['client_cleanup_started','client_cleanup_complete'])
                    self.assertEqual('turn_acknowledged' in phases,name!='lost')
                    self.assertEqual('telemetry_validated' in phases,name=='post_validation')
                    self.assertIsNotNone(proc.poll())
                    for row in rows:self.assertEqual(set(row),{'phase','reason','monotonic_ms'})
                finally:j.close()

    def test_journal_failure_prevents_turn_and_still_cleans(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=PhaseJournal.create(Path(tmp)/'journal');proc=FakeClient(frames());r=evidence()
            append=j.append
            def fail_intent(phase,reason='none'):
                if phase=='turn_write_intent':raise OSError('journal write failed')
                append(phase,reason)
            try:
                with patch.object(j,'append',side_effect=fail_intent),self.assertRaises(d.DiagnosticFailure):
                    d.client_exchange(proc,r,d.h.digest(d.h.canonical(r)),j,lambda:100)
                self.assertNotIn('"method": "turn/start"',proc.stdin.getvalue())
                self.assertTrue(proc.killed)
            finally:j.close()

    def test_short_turn_write_never_marks_flush_or_replays(self):
        class ShortStream(KeptStream):
            def write(self,line):
                if '"method": "turn/start"' in line:
                    super().write(line[:len(line)//2]);return len(line)//2
                return super().write(line)
        with tempfile.TemporaryDirectory() as tmp:
            j=PhaseJournal.create(Path(tmp)/'journal');proc=FakeClient(frames());proc.stdin=ShortStream();r=evidence()
            try:
                with self.assertRaises(d.h.Refusal):d.client_exchange(proc,r,d.h.digest(d.h.canonical(r)),j,lambda:100)
                phases=[row['phase'] for row in j.records()]
                self.assertIn('turn_write_intent',phases)
                self.assertNotIn('turn_flushed',phases)
                self.assertNotIn('turn_acknowledged',phases)
                self.assertLessEqual(proc.stdin.getvalue().count('"method": "turn/start"'),1)
                self.assertTrue(proc.killed)
            finally:j.close()

    def test_failed_cleanup_not_marked_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            j=PhaseJournal.create(Path(tmp)/'journal');proc=FakeClient(frames()[:3],cleanup_fails=True);r=evidence()
            try:
                with self.assertRaises(OSError):d.client_exchange(proc,r,d.h.digest(d.h.canonical(r)),j,lambda:100)
                self.assertEqual(j.records()[-1]['phase'],'client_cleanup_failed')
            finally:j.close()

    def test_bounds_labels_exclusive_creation_and_torn_tail(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'journal';j=PhaseJournal.create(path)
            try:
                with self.assertRaises(FileExistsError):PhaseJournal.create(path)
                with self.assertRaises(d.h.Refusal):j.append('private-path')
                with self.assertRaises(d.h.Refusal):j.append('refused','private-error')
                for _ in range(MAX_RECORDS):j.append('controller_started')
                with self.assertRaises(d.h.Refusal):j.append('controller_started')
                self.assertLessEqual(path.stat().st_size,MAX_BYTES)
                os.write(j.fd,b'{')
                with self.assertRaises(d.h.Refusal):j.records()
            finally:j.close()

    def test_live_gates_cannot_be_opened_by_positive_evidence(self):
        r=evidence()
        with patch.object(d.h,'bounded_process') as launch,patch.object(d,'reserve') as reserve:
            with self.assertRaises(d.h.Refusal):d.dispatch(r,d.h.digest(d.h.canonical(r)))
            with self.assertRaises(d.h.Refusal):d.worker()
            launch.assert_not_called();reserve.assert_not_called()


if __name__=='__main__':unittest.main()
