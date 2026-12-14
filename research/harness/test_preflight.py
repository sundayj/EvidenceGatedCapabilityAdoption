"""Synthetic records only; this module never retrieves account or provider data."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import preflight as p
import runner as h


def example():
    now = 2000000000
    policy = {'max_age_seconds': 60, 'account_sha256': 'a' * 64,
              'model_id': 'synthetic-model', 'snapshot_id': 'synthetic-snapshot-1',
              'effort': 'medium', 'runtime_sha256': 'b' * 64, 'manifest_sha256': 'c' * 64,
              'quota': {'window-one': {'metric': 'used_percent', 'threshold': 70},
                        'window-two': {'metric': 'remaining_tokens', 'threshold': 100}}}
    manifest = {key: policy[key] for key in ('model_id', 'snapshot_id', 'effort', 'runtime_sha256')}
    manifest.update(d_commit=p.GOVERNING_COMMIT, d_blob=p.GOVERNING_BLOB, d_sha256=p.GOVERNING_SHA256)
    policy['manifest_sha256'] = h.digest(h.canonical(manifest))
    common = {'observed_at': now - 1, 'receipt_sha256': 'd' * 64, 'account_sha256': 'a' * 64}
    return {'kind': 'synthetic', 'now': now, 'policy': policy, 'manifest': manifest,
            'facts': {
                'account': dict(common, auth_mode='chatgpt', plan_kind='personal_subscription'),
                'billing': dict(common, spendable_credits=0, auto_reload=False, paid_fallback=False),
                'quota': dict(common, windows={
                    'window-one': {'metric': 'used_percent', 'value': 50, 'reset_at': now + 100,
                                   'reset_basis': 'observed_provider_schedule'},
                    'window-two': {'metric': 'remaining_tokens', 'value': 101, 'reset_at': now + 200,
                                   'reset_basis': 'observed_provider_schedule'}}),
                'runtime': dict(common, model_id=policy['model_id'], snapshot_id=policy['snapshot_id'],
                                effort='medium', runtime_sha256='b' * 64, manifest_sha256=policy['manifest_sha256'],
                                d_commit=p.GOVERNING_COMMIT, d_blob=p.GOVERNING_BLOB,
                                d_sha256=p.GOVERNING_SHA256)},
            'prerequisites': {name: {'status': 'verified', 'receipt_sha256': 'e' * 64,
                                     'manifest_sha256': policy['manifest_sha256']} for name in p.PREREQUISITES}}


class PreflightTests(unittest.TestCase):
    def test_operational_observation_policy_cli_and_refusals(self):
        record=example()
        record['policy']['billing_policy']='zero_credit_observation_v1'
        record['facts']['billing'].update(paid_fallback='unavailable_unverified',
            routing='chatgpt_only_no_api',credits_changed=False,included_allowance_verified=True)
        self.assertTrue(p.qualify(record)['synthetic_policy_pass'])
        for section in ('account','billing','quota','runtime'):
            for key in record['facts'][section]:
                bad=copy.deepcopy(record);del bad['facts'][section][key];self.refused(bad)
            bad=copy.deepcopy(record);bad['facts'][section]['observed_at']=0;self.refused(bad)
        for key,value in [('spendable_credits',1),('spendable_credits',None),('spendable_credits',float('inf')),
                          ('auto_reload',None),('auto_reload',True),('paid_fallback',False),
                          ('routing','api'),('credits_changed',True),('included_allowance_verified',False)]:
            bad=copy.deepcopy(record);bad['facts']['billing'][key]=value;self.refused(bad)
        bad=copy.deepcopy(record);bad['facts']['account']['auth_mode']='api_key';self.refused(bad)
        bad=copy.deepcopy(record);bad['policy']['billing_policy']='unknown';self.refused(bad)
        for name in p.PREREQUISITES:
            bad=copy.deepcopy(record);bad['prerequisites'][name]['status']='unknown';self.refused(bad)
        with tempfile.TemporaryDirectory(dir=h.ROOT.parents[1]/'.harness-local') as tmp:
            path=Path(tmp)/'record.json';path.write_bytes(h.canonical(record))
            for command,code in [('preflight',0),('run',2)]:
                result=subprocess.run([sys.executable,str(h.ROOT/'runner.py'),command,str(path)],capture_output=True,text=True,timeout=5)
                self.assertEqual(result.returncode,code,result.stdout+result.stderr)
                self.assertFalse(json.loads(result.stdout)['runnable'])
            self.assertFalse(p.qualify(record)['actual_readiness'])

    def refused(self, record):
        report = p.qualify(record)
        self.assertFalse(report['synthetic_policy_pass'])
        self.assertFalse(report['runnable'])
        self.assertFalse(report['actual_readiness'])

    def test_positive_is_quarantined_and_deterministic(self):
        record = example()
        self.assertEqual(p.qualify(record), p.qualify(copy.deepcopy(record)))
        report = p.qualify(record)
        self.assertTrue(report['synthetic_policy_pass'])
        self.assertEqual(report['verdict'], 'quarantined_synthetic_pass')
        self.assertFalse(report['runnable'])
        self.assertFalse(report['actual_readiness'])
        record['kind'] = 'authoritative'
        self.refused(record)

    def test_missing_and_unknown_fields(self):
        original = example()
        for section in ('account', 'billing', 'quota', 'runtime'):
            for key in original['facts'][section]:
                with self.subTest(section=section, key=key):
                    record = example()
                    del record['facts'][section][key]
                    self.refused(record)
        for key in original['policy']:
            record = example(); del record['policy'][key]; self.refused(record)
        for key in ('model_id', 'snapshot_id', 'effort'):
            record = example(); record['policy'][key] = 'unknown'; self.refused(record)
        for invalid in (None, [], {}, 'unknown', 3):
            self.refused(invalid)
        record = example(); record['facts']['billing']['extra'] = True; self.refused(record)

    def test_account_auth_and_billing(self):
        for section in ('account', 'billing', 'quota', 'runtime'):
            record = example(); record['facts'][section]['account_sha256'] = 'f' * 64; self.refused(record)
        for auth in (None, 'unknown', 'api_key', 'chatgptAuthTokens', True):
            record = example(); record['facts']['account']['auth_mode'] = auth; self.refused(record)
        for credit in (None, '0', False, 1, -1, float('nan'), float('inf'), 10 ** 1000):
            record = example(); record['facts']['billing']['spendable_credits'] = credit; self.refused(record)
        for key in ('auto_reload', 'paid_fallback'):
            for value in (None, True, 'false', 0):
                record = example(); record['facts']['billing'][key] = value; self.refused(record)

    def test_freshness_of_every_observation(self):
        for section in ('account', 'billing', 'quota', 'runtime'):
            for timestamp in (None, 'now', float('nan'), float('inf'), 1999999939, 2000000001):
                record = example(); record['facts'][section]['observed_at'] = timestamp; self.refused(record)
        for value in (None, False, float('nan'), float('inf'), -1):
            record = example(); record['now'] = value; self.refused(record)
        for value in (None, 0, -1, float('nan'), float('inf')):
            record = example(); record['policy']['max_age_seconds'] = value; self.refused(record)

    def test_quota_units_headroom_and_no_earned_reset(self):
        for key, value in [('metric', 'remaining_tokens'), ('value', None), ('value', 71),
                           ('value', -1), ('value', float('nan')), ('value', float('inf')),
                           ('reset_at', 2000000000), ('reset_at', None),
                           ('reset_basis', 'elapsed_time_assumption')]:
            record = example(); record['facts']['quota']['windows']['window-one'][key] = value
            self.refused(record)
        for value in (0, 99, 100.5, '101', None):
            record = example(); record['facts']['quota']['windows']['window-two']['value'] = value
            self.refused(record)
        for value in ({}, None, []):
            record = example(); record['facts']['quota']['windows'] = value; self.refused(record)
            record = example(); record['policy']['quota'] = value; self.refused(record)
        record = example(); del record['facts']['quota']['windows']['window-two']; self.refused(record)

    def test_model_runtime_manifest_and_governing_pin(self):
        for key in ('model_id', 'snapshot_id', 'effort', 'runtime_sha256', 'manifest_sha256',
                    'd_commit', 'd_blob', 'd_sha256'):
            for value in (None, 'unknown'):
                record = example(); record['facts']['runtime'][key] = value; self.refused(record)
        record = example()
        record['policy']['model_id'] = record['facts']['runtime']['model_id'] = 'gpt-6-astra'
        record['policy']['snapshot_id'] = record['facts']['runtime']['snapshot_id'] = None
        self.refused(record)  # candidate ID does not establish a snapshot
        record = example(); record['facts']['runtime']['d_sha256'] = '2feec5403518846a52f7caad355c48dfc8508df8a2473b7c6ff6b41ae437f89e'
        self.refused(record)
        for key in example()['manifest']:
            record = example(); record['manifest'][key] = 'mismatch'; self.refused(record)
        record = example()
        record['manifest']['d_commit'] = '4e10baf229dbb2648d358c3a4bd320b89cdcc1b9'
        record['policy']['manifest_sha256'] = h.digest(h.canonical(record['manifest']))
        record['facts']['runtime']['manifest_sha256'] = record['policy']['manifest_sha256']
        for item in record['prerequisites'].values(): item['manifest_sha256'] = record['policy']['manifest_sha256']
        self.assertIn('manifest_governing_d_mismatch', p.qualify(record)['errors'])

    def test_prerequisites_require_receipts_bound_to_manifest(self):
        for name in p.PREREQUISITES:
            for key, value in (('status', 'unknown'), ('receipt_sha256', None), ('manifest_sha256', 'f'*64)):
                record = example(); record['prerequisites'][name][key] = value; self.refused(record)
            record = example(); del record['prerequisites'][name]; self.refused(record)

    def test_strict_json_and_cli_no_launch_for_positive_or_forged(self):
        scratch = h.ROOT.parents[1] / '.harness-local'
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as temporary:
            path = Path(temporary) / 'record.json'
            for data in (b'{"kind": "synthetic", "kind": "authoritative"}', b'{"now":NaN}',
                         b'{"now":Infinity}', b'bad JSON'):
                with self.assertRaises(ValueError): p.load_record(data)
                path.write_bytes(data)
                result = subprocess.run([sys.executable, str(h.ROOT/'runner.py'), 'preflight', str(path)],
                                        capture_output=True, text=True, timeout=5)
                self.assertEqual(result.returncode, 2)
                self.assertNotIn('Traceback', result.stderr)
            path.write_bytes(b'[' * 2000 + b']' * 2000)
            result = subprocess.run([sys.executable, str(h.ROOT/'runner.py'), 'preflight', str(path)],
                                    capture_output=True, text=True, timeout=5)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn('Traceback', result.stderr)
            path.write_bytes(h.canonical(example()))
            result = subprocess.run([sys.executable, str(h.ROOT/'runner.py'), 'preflight', str(path)],
                                    capture_output=True, text=True, timeout=5)
            self.assertEqual(result.returncode, 0)
            self.assertFalse(json.loads(result.stdout)['runnable'])
            for value in (example(), dict(example(), runnable=True, authoritative=True)):
                path.write_bytes(h.canonical(value))
                result = subprocess.run([sys.executable, str(h.ROOT/'runner.py'), 'run', str(path)],
                                        capture_output=True, text=True, timeout=5)
                self.assertEqual(result.returncode, 2)
                self.assertIn('real_launch_disabled', result.stdout)

    def test_frozen_proposal_bytes_and_governing_git_fingerprint(self):
        proposal = (h.ROOT/'proposed-smoke.json').read_bytes()
        self.assertEqual(h.digest(proposal), 'e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba')
        self.assertEqual((h.ROOT/'proposed-smoke.sha256').read_bytes(),
                         (h.digest(proposal)+'  proposed-smoke.json\n').encode())
        blob = subprocess.check_output(['git', '--no-replace-objects', 'cat-file', 'blob', p.GOVERNING_BLOB],
                                       cwd=h.ROOT.parents[1])
        self.assertEqual(h.digest(blob), p.GOVERNING_SHA256)
        identity = subprocess.check_output(['git', '--no-replace-objects', 'rev-parse',
                    p.GOVERNING_COMMIT + ':skills/evidence-gated-capability-adoption/SKILL.md'],
                    cwd=h.ROOT.parents[1]).decode().strip()
        self.assertEqual(identity, p.GOVERNING_BLOB)
        self.assertEqual(h.digest(blob.replace(b'\n', b'\r\n')),
                         '2feec5403518846a52f7caad355c48dfc8508df8a2473b7c6ff6b41ae437f89e')


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--write-example':
        h.write_new(Path(sys.argv[2]), h.canonical(example()))
        print('synthetic example written; not dispatch evidence')
    else:
        unittest.main()
