import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

import runner as h


class HarnessTests(unittest.TestCase):
    def setUp(self):
        scratch = h.ROOT.parents[1] / '.harness-local'
        scratch.mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def fake(self, mode):
        run = self.root / mode
        run.mkdir()
        result = h.bounded_process([sys.executable, str(h.ROOT / 'fake_cli.py'), mode],
                                   run, h.clean_env(self.root), 0.6 if mode == 'timeout' else 5,
                                   run / 'raw')
        events = h.parse_events((run / 'raw/stdout.raw').read_bytes())
        return result, events, run

    def test_fake_success_and_unique_tool_count(self):
        result, events, _ = self.fake('success')
        self.assertEqual(result['exit_code'], 0)
        self.assertFalse(result['host_isolation_verified'])
        self.assertTrue(events['qualified'])
        self.assertEqual(events['unique_tool_count'], 1)
        self.assertEqual(events['usage']['input_tokens'], 10)
        self.assertEqual(events['usage']['cached_input_tokens'], 3)
        self.assertIsNone(events['reasoning_tokens'])

    def test_negative_malformed_and_missing(self):
        for mode in ('negative', 'malformed', 'missing'):
            with self.subTest(mode=mode):
                result, events, _ = self.fake(mode)
                self.assertFalse(events['qualified'])
                self.assertIsNone(events['usage'])
                if mode == 'negative':
                    self.assertEqual(result['exit_code'], 7)

    def test_timeout_and_normal_exit_kill_descendants(self):
        for mode in ('timeout', 'orphan'):
            with self.subTest(mode=mode):
                result, _, run = self.fake(mode)
                self.assertEqual(result['timeout'], mode == 'timeout')
                self.assertTrue((run / 'child.pid').exists())
                time.sleep(2.2)
                self.assertFalse((run / 'escaped-child.txt').exists())
                if os.name == 'nt':
                    import ctypes
                    kernel = ctypes.WinDLL('kernel32')
                    kernel.OpenProcess.restype = ctypes.c_void_p
                    kernel.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
                    kernel.WaitForSingleObject.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
                    kernel.CloseHandle.argtypes = [ctypes.c_void_p]
                    handle = kernel.OpenProcess(0x100000, False, int((run / 'child.pid').read_text()))
                    if handle:
                        self.assertEqual(kernel.WaitForSingleObject(handle, 0), 0)
                        kernel.CloseHandle(handle)

    def test_invalid_schema_and_usage_refused(self):
        for value in [[], {'type': 'new.schema'}, {'type': 'turn.completed', 'usage': {}},
                      {'type': 'turn.completed', 'usage': {'input_tokens': True, 'cached_input_tokens': 0, 'output_tokens': 0}},
                      {'type': 'turn.completed', 'usage': {'input_tokens': 1, 'cached_input_tokens': 2, 'output_tokens': 0}}]:
            self.assertFalse(h.parse_events(json.dumps(value).encode())['qualified'])
        self.assertFalse(h.parse_events(b'\xff')['qualified'])

    def test_reproducible_baseline_and_allowlist(self):
        first, second = self.root / 'a', self.root / 'b'
        self.assertEqual(h.stage_r001(first, self.root), h.stage_r001(second, self.root))
        files = h.safe_files(first)
        self.assertEqual(set(files), {'app.py', 'fixture_config.py', 'pyproject.toml', 'AGENTS.md'})
        expected = {k: h.digest(v) for k, v in files.items()}
        h.assert_clean_bundle(files, expected)
        self.assertEqual(h.git(first, 'remote', env=h.clean_env(self.root)), b'')
        self.assertEqual(len(h.git(first, 'rev-list', '--all', env=h.clean_env(self.root)).splitlines()), 1)
        with self.assertRaises(h.Refusal):
            h.stage_r001(first, self.root)

    def test_capture_untracked_ignored_and_all_branch_history(self):
        repo = self.root / 'repo'
        h.stage_r001(repo, self.root)
        env = h.clean_env(self.root)
        env.update(GIT_AUTHOR_NAME='Test', GIT_COMMITTER_NAME='Test',
                   GIT_AUTHOR_EMAIL='test@example.invalid', GIT_COMMITTER_EMAIL='test@example.invalid')
        h.git(repo, 'checkout', '-b', 'audit-only', env=env)
        (repo / 'branch.txt').write_text('alternate solution')
        h.git(repo, 'add', 'branch.txt', env=env)
        h.git(repo, '-c', 'commit.gpgsign=false', 'commit', '-m', 'Synthetic', env=env)
        h.git(repo, 'checkout', 'main', env=env)
        (repo / 'new.txt').write_text('untracked')
        (repo / '.gitignore').write_text('ignored.txt\n')
        (repo / 'ignored.txt').write_text('also capture')
        record = h.capture(repo, self.root / 'capture', self.root)
        self.assertIn('new.txt', record['files'])
        self.assertIn('ignored.txt', record['files'])
        self.assertNotIn('branch.txt', record['files'])
        self.assertEqual(len(record['commits']), 2)
        self.assertTrue(any('refs/heads/audit-only' in r for r in record['refs']))
        h.git(repo, 'bundle', 'verify', str(self.root / 'capture/history.bundle'), env=env)

    def test_contamination_refusal_and_no_credentials_in_child_env(self):
        env = h.clean_env(self.root)
        for key in ('OPENAI_API_KEY', 'CODEX_ACCESS_TOKEN', 'ANTHROPIC_API_KEY', 'BENCH_APP',
                    'TOOL_PROFILE', 'BENCH_CONFIG_MODE', 'PYTHONPATH', 'NODE_OPTIONS'):
            self.assertNotIn(key, env)
        good = {'app.py': b'print(1)\n'}
        expected = {k: h.digest(v) for k, v in good.items()}
        with self.assertRaises(h.Refusal):
            h.assert_clean_bundle(dict(good, hidden=b'control'), expected)
        with self.assertRaises(h.Refusal):
            h.assert_clean_bundle({'app.py': b'other arm'}, expected)
        with self.assertRaises(h.Refusal):
            h.assert_clean_bundle(good, expected, (b'print',))

    def test_review_bundle_no_audit_metadata_and_fail_closed_on_unknown(self):
        snapshot = self.root / 'snapshot'
        (snapshot / 'tree').mkdir(parents=True)
        (snapshot / 'tree/app.py').write_bytes(b'print(1)\n')
        (snapshot / 'stdout.raw').write_text('credential-canary arm-D author private-location')
        h.review_bundle(snapshot, self.root / 'review', ['app.py'], {'task.txt': b'Fix behavior'},
                        (b'credential-canary', b'private-location'))
        self.assertEqual(set(h.safe_files(self.root / 'review')), {'app.py', 'task.txt'})
        (snapshot / 'tree/product.md').write_text('Product documentation')
        with self.assertRaises(h.Refusal):
            h.review_bundle(snapshot, self.root / 'bad', ['app.py'], {})
        with self.assertRaises(h.Refusal):
            h.review_bundle(snapshot, self.root / 'bad', ['app.py', 'product.md'], {}, (b'Product',))
        with self.assertRaises(h.Refusal):
            h.review_bundle(snapshot, self.root / 'bad', ['app.py', 'product.md'], {'../escape': b'x'})

    def test_symlink_or_junction_refused(self):
        root = self.root / 'files'
        root.mkdir()
        outside = self.root / 'outside'
        outside.mkdir()
        if os.name == 'nt':
            subprocess.run(['cmd', '/d', '/c', 'mklink', '/J', str(root / 'escape'), str(outside)],
                           capture_output=True, check=True)
        else:
            (root / 'escape').symlink_to(outside, target_is_directory=True)
        with self.assertRaises(h.Refusal):
            h.safe_files(root)

    def test_live_launch_always_disabled(self):
        for manifest in ({}, {'runnable': True, 'isolation_verified': True, 'no_paid_fallback': True}):
            with self.assertRaisesRegex(h.Refusal, 'real_launch_disabled'):
                h.launch(manifest)
        path = self.root / 'forged.json'
        path.write_text('{"runnable":true}')
        result = subprocess.run([sys.executable, str(h.ROOT / 'runner.py'), 'run', str(path)],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 2)
        self.assertIn('real_launch_disabled', result.stdout)

    def test_standalone_cli_all_simulations_and_immutable_attempt(self):
        expected = {'success': None, 'negative': 'process_nonzero', 'malformed': 'telemetry_invalid',
                    'missing': 'telemetry_invalid', 'timeout': 'timeout', 'orphan': 'telemetry_invalid'}
        for mode, failure in expected.items():
            destination = self.root / ('cli-' + mode)
            command = [sys.executable, str(h.ROOT / 'runner.py'), 'simulate', mode,
                       '--output', str(destination)]
            result = subprocess.run(command, capture_output=True, text=True, timeout=15)
            self.assertEqual(result.returncode, 0 if mode == 'success' else 2, result.stdout + result.stderr)
            self.assertEqual(json.loads(result.stdout)['failure_class'], failure)
            attempt = (destination / 'attempt.json').read_bytes()
            self.assertFalse(json.loads(attempt)['agent_execution'])
            again = subprocess.run(command, capture_output=True, timeout=5)
            self.assertEqual(again.returncode, 2)
            self.assertEqual((destination / 'attempt.json').read_bytes(), attempt)


if __name__ == '__main__':
    unittest.main()
