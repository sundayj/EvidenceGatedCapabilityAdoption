"""Deterministic proposed manifest; regeneration never enables execution."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import runner as h

REPO = h.ROOT.parents[1]


def source(pin, path):
    return subprocess.check_output(['git', 'show', pin + ':' + path], cwd=REPO)


def build():
    prereg = source(h.PROTOCOL, 'research/egca-self-ablation-preregistration.md')
    text = prereg.decode('utf-8')
    treatments = {'A': ''}
    for arm, next_arm in (('B', 'C'), ('C', 'D'), ('D', None)):
        section = text.split('### 5.' + str('ABCD'.index(arm) + 1) + ' Arm ' + arm)[1]
        section = section.split('\n## ')[0].split('\n### ')[0]
        quote = [line[1:].removeprefix(' ') for line in section.splitlines() if line.startswith('>')]
        treatments[arm] = '\n'.join(quote) + '\n'
    source_records = json.loads((h.ROOT / 'source-provenance.json').read_text())
    evidence_paths = ['research/benchmark-task-taxonomy.md', 'research/benchmark-task-candidate-ledger.md',
                      'research/benchmark-task-manifest.schema.json',
                      'research/task-envelopes/R-001-click-option-source.md',
                      'research/task-envelopes/R-005-koa-cross-cutting-policy.md']
    inherited = {path: h.digest(source(h.SOURCE, path)) for path in evidence_paths}
    skill_paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', h.ORIGINAL_D,
                                           'skills/evidence-gated-capability-adoption'], cwd=REPO).decode().splitlines()
    skill = {p: h.digest(source(h.ORIGINAL_D, p)) for p in skill_paths}
    local = REPO / '.harness-local'
    local.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=local) as temporary:
        base = Path(temporary)
        baseline = h.stage_r001(base / 'repo', base)
        bundle = {p: h.digest(data) for p, data in h.safe_files(base / 'repo').items()}
    hashes = {p.relative_to(h.ROOT).as_posix(): h.digest(p.read_bytes())
              for p in sorted(h.ROOT.rglob('*'))
              if p.is_file() and 'node_modules' not in p.parts and '__pycache__' not in p.parts
              and (p.suffix in ('.py', '.js', '.toml') or p.name in
                   ('requirements.lock', 'package-lock.json', 'package.json', 'prompt.txt'))}
    seed = 'self-ablation-proposed-smoke-v1'
    return {
        'schema_version': 1, 'status': 'proposed_non_runnable_smoke', 'runnable': False,
        'protocol_commit': h.PROTOCOL, 'protocol_sha256': h.digest(prereg),
        'source_commit': h.SOURCE, 'inherited_contract_hashes': inherited,
        'source_provenance_sha256': h.digest(h.canonical(source_records)),
        'fixture_amendments_sha256': h.digest((h.ROOT / 'fixture-amendments.json').read_bytes()),
        'task': {'id': 'R-001', 'stratum': 'S2-reuse', 'provenance': 'synthetic-brownfield',
                 'confirmatory_excluded': True, 'baseline_commit': baseline, 'agent_bundle': bundle,
                 'prompt_sha256': h.digest((h.R001 / 'prompt.txt').read_bytes()),
                 'old_prompt_sha256': source_records['files']['research/fixtures/R-001-click-config-defaults/prompt.txt']['sha256'],
                 'prompt_change': 'config.py -> fixture_config.py only',
                 'neutrality_review': None, 'baseline_comment_review': None,
                 'hidden_tests_sha256': h.digest((h.R001 / 'tests/test_hidden.py').read_bytes())},
        'R005': {'status': 'calibration_only_not_admitted', 'independent_classification': None},
        'treatments': {a: {'text': t, 'sha256': h.digest(t.encode())} for a, t in treatments.items()},
        'D': {'governing_commit': h.ORIGINAL_D, 'governing_blob': 'eb142dedb09e7aece5eac6ced05ff54d5b43b08e',
              'skill_package_hashes': skill, 'proposed_substitution': '4e10baf229dbb2648d358c3a4bd320b89cdcc1b9',
              'substitution_approved': None, 'prior_treatment_output_absence_confirmed': None,
              'cross_study_freeze': None},
        'runtime': {'python': '3.14.3', 'node_calibration_only': '24.11.0', 'click': '8.5.0',
                    'pytest': '9.0.2', 'codex_observed': '0.154.0', 'execution_os_image_digest': None,
                    'execution_cli_digest': None, 'execution_dependency_image_digest': None,
                    'model_exact_id': None, 'model_snapshot': None, 'model_available': None,
                    'reasoning_effort': 'medium', 'sampling_settings': None,
                    'cli_discovery_verified': None, 'live_event_schema_verified': None},
        'policy': {'maximum_runs': 4, 'agent_timeout_seconds': 600, 'evaluator_timeout_seconds': 60,
                   'automatic_retries': 0, 'parallel_runs': 1, 'network': 'deny_agent_tool_network',
                   'sandbox': 'workspace-write', 'approval_prompts': 'never',
                   'final_solution': 'checked_out_working_tree', 'other_refs': 'fidelity_audit_only',
                   'manual_intervention': 'invalidates_smoke_fidelity', 'missing_usage': None,
                   'no_token_cap_claim': True},
        'randomization': {'algorithm': 'sort arms by SHA256(UTF8(seed + colon + arm))', 'seed': seed,
                          'order': sorted('ABCD', key=lambda a: h.digest((seed + ':' + a).encode()))},
        'isolation': {'verified_boundary': None, 'fresh_home': None, 'no_shared_writable_state': None,
                      'hidden_test_inaccessibility': None, 'credential_nonexposure': None,
                      'no_global_skills_memories_hooks_connectors': None, 'network_enforcement': None},
        'billing': {'observed_login_type': 'ChatGPT', 'dedicated_auth': None, 'included_quota': None,
                    'no_paid_fallback_evidence': None, 'incremental_cost': None, 'pricing_metadata': None},
        'review': {'independent_reviewers': None, 'blinding_qualification': None, 'six_dimensions_unchanged': True},
        'execution_window': None, 'implementation_hashes': hashes,
        'blocking': ['real_launcher_not_implemented', 'isolation_unverified', 'no_paid_fallback_unverified',
                     'exact_model_unresolved', 'cli_skill_discovery_and_live_schema_unverified',
                     'D_substitution_and_cross_study_freeze_pending', 'prior_output_confirmation_pending',
                     'independent_neutrality_and_blinding_reviews_pending', 'execution_runtime_image_unfrozen',
                     'execution_window_and_authorization_absent']}


if __name__ == '__main__':
    data = h.canonical(build())
    path = h.ROOT / 'proposed-smoke.json'
    checksum = (h.digest(data) + '  proposed-smoke.json\n').encode()
    if '--check' in sys.argv:
        valid = path.read_bytes() == data and path.with_suffix('.sha256').read_bytes() == checksum
        print('manifest reproducible' if valid else 'manifest drift')
        sys.exit(0 if valid else 1)
    path.write_bytes(data)
    path.with_suffix('.sha256').write_bytes(checksum)
    print(h.digest(data))
