"""Pure offline record checks. A positive synthetic verdict NEVER permits dispatch.

No account lookup, auth-file access, provider RPC, clock read, or launch adapter.
Policy and observations are inputs, not trusted attestations. Output is codes only.
"""
import json
import math
import re
from runner import canonical, digest

GOVERNING_COMMIT = '20718957c333dcde9ddf0dbdb0dd36d7c73c9072'
GOVERNING_BLOB = 'eb142dedb09e7aece5eac6ced05ff54d5b43b08e'
# Independently recomputed from the local Git blob, not from the frozen proposal.
GOVERNING_SHA256 = '29e6070159f80384ec0b0dbf142c615f8fedd31e0b8329536fff3d2597759c34'
PREREQUISITES = (
    'worker_isolation', 'credential_and_network_denial', 'grader_handoff',
    'blinding_and_two_reviewers', 'fixture_neutrality', 'governing_d_reconciled',
    'prior_output_and_cross_study_review', 'live_telemetry_qualification',
    'prospective_manifest_approval', 'separate_smoke_authorization',
)


def load_record(data):
    """Reject JSON duplicate keys and NaN/Infinity before policy evaluation."""
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('duplicate_key')
            result[key] = value
        return result
    def constant(_):
        raise ValueError('nonfinite_json')
    return json.loads(data, object_pairs_hook=pairs, parse_constant=constant)


def finite(value):
    try:
        return type(value) in (int, float) and math.isfinite(value)
    except OverflowError:
        return False


def sha(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value) is not None


def label(value):
    return (isinstance(value, str) and value.lower() not in
            {'unknown', 'unavailable', 'default', 'latest', 'none', 'null'}
            and bool(re.fullmatch('[a-zA-Z0-9_.:-]{1,128}', value)))


def qualify(record):
    """Deterministic verdict for an explicitly synthetic, sanitized evidence record.

    now/max_age_seconds are supplied, never inferred. Epoch seconds are UTC.
    Each fact must have its own observation time and receipt digest. These digests
    identify supplied receipts; this module does not authenticate their issuers.
    """
    errors = set()
    def require(condition, code):
        if not condition:
            errors.add(code)

    def obj(value, keys, code):
        if not isinstance(value, dict) or set(value) != set(keys):
            errors.add(code)
        return value if isinstance(value, dict) else {}

    record = obj(record, ('kind', 'now', 'policy', 'manifest', 'facts', 'prerequisites'), 'record_schema')
    require(record.get('kind') == 'synthetic', 'synthetic_only_no_authoritative_adapter')
    now = record.get('now')
    require(finite(now) and now >= 0, 'invalid_now')
    supplied_policy = record.get('policy')
    operational = isinstance(supplied_policy, dict) and 'billing_policy' in supplied_policy
    policy = obj(supplied_policy, (*(['billing_policy'] if operational else []), 'max_age_seconds', 'account_sha256', 'model_id',
        'snapshot_id', 'effort', 'runtime_sha256', 'manifest_sha256', 'quota'), 'policy_schema')
    age = policy.get('max_age_seconds')
    if operational:
        require(policy.get('billing_policy') == 'zero_credit_observation_v1', 'unknown_billing_policy')
    require(finite(age) and age > 0, 'invalid_freshness_policy')
    for key in ('account_sha256', 'runtime_sha256', 'manifest_sha256'):
        require(sha(policy.get(key)), 'invalid_policy_' + key)
    for key in ('model_id', 'snapshot_id', 'effort'):
        require(label(policy.get(key)), 'unresolved_policy_' + key)
    require(policy.get('snapshot_id') != policy.get('model_id'), 'snapshot_cannot_be_inferred_from_model_id')
    manifest = obj(record.get('manifest'), ('model_id', 'snapshot_id', 'effort', 'runtime_sha256',
                   'd_commit', 'd_blob', 'd_sha256'), 'manifest_contract_schema')
    require(digest(canonical(manifest)) == policy.get('manifest_sha256'), 'manifest_content_digest_mismatch')
    for key in ('model_id', 'snapshot_id', 'effort', 'runtime_sha256'):
        require(manifest.get(key) == policy.get(key) and manifest.get(key) is not None,
                'manifest_' + key + '_mismatch')
    require(manifest.get('d_commit') == GOVERNING_COMMIT and manifest.get('d_blob') == GOVERNING_BLOB
            and manifest.get('d_sha256') == GOVERNING_SHA256, 'manifest_governing_d_mismatch')
    # No alias -> snapshot mapping exists. A nonempty authoritative snapshot must
    # eventually be supplied separately, or a new prospective policy is needed.
    facts = obj(record.get('facts'), ('account', 'billing', 'quota', 'runtime'), 'facts_schema')

    def fact(name, fields):
        value = obj(facts.get(name), (*fields, 'observed_at', 'receipt_sha256'), name + '_schema')
        timestamp = value.get('observed_at')
        require(sha(value.get('receipt_sha256')), name + '_receipt_missing')
        valid = finite(timestamp) and finite(now) and finite(age) and age > 0
        require(valid and 0 <= now - timestamp <= age, name + '_stale_or_unknown')
        return value

    account = fact('account', ('account_sha256', 'auth_mode', 'plan_kind'))
    require(sha(account.get('account_sha256')) and
            account.get('account_sha256') == policy.get('account_sha256'), 'account_mismatch')
    require(account.get('auth_mode') == 'chatgpt', 'auth_mode_not_subscription')
    require(account.get('plan_kind') == 'personal_subscription', 'account_plan_unknown')
    billing = fact('billing', ('account_sha256', 'spendable_credits', 'auto_reload', 'paid_fallback',
        *(['routing', 'credits_changed', 'included_allowance_verified'] if operational else [])))
    require(sha(billing.get('account_sha256')) and
            billing.get('account_sha256') == policy.get('account_sha256'), 'billing_account_mismatch')
    credit = billing.get('spendable_credits')
    require(finite(credit) and credit == 0, 'explicit_zero_spendable_credits_required')
    require(billing.get('auto_reload') is False, 'auto_reload_not_explicitly_off')
    if operational:
        require(billing.get('paid_fallback') == 'unavailable_unverified', 'fallback_control_must_be_honest')
        require(billing.get('routing') == 'chatgpt_only_no_api', 'paid_or_unknown_routing')
        require(billing.get('credits_changed') is False, 'credits_changed_or_unknown')
        require(billing.get('included_allowance_verified') is True, 'included_allowance_unverified')
    else:
        require(billing.get('paid_fallback') is False, 'paid_fallback_not_explicitly_off')

    quota = fact('quota', ('account_sha256', 'windows'))
    require(sha(quota.get('account_sha256')) and
            quota.get('account_sha256') == policy.get('account_sha256'), 'quota_account_mismatch')
    required = policy.get('quota')
    windows = quota.get('windows')
    require(isinstance(required, dict) and bool(required), 'quota_policy_missing')
    require(isinstance(windows, dict) and bool(windows), 'quota_windows_missing')
    required = required if isinstance(required, dict) else {}
    windows = windows if isinstance(windows, dict) else {}
    require(set(required) == set(windows), 'quota_window_mismatch')
    for name, rule in required.items():
        require(label(name), 'quota_window_name')
        rule = obj(rule, ('metric', 'threshold'), 'quota_rule_schema')
        window = obj(windows.get(name), ('metric', 'value', 'reset_at', 'reset_basis'), 'quota_window_schema')
        metric, threshold, value = rule.get('metric'), rule.get('threshold'), window.get('value')
        require(metric in ('used_percent', 'remaining_tokens') and window.get('metric') == metric,
                'quota_unit_mismatch')
        require(finite(threshold) and threshold >= 0 and finite(value) and value >= 0,
                'quota_value_missing_or_nonfinite')
        if finite(threshold) and finite(value):
            if metric == 'used_percent':
                require(0 <= value <= 100 and 0 <= threshold < 100 and value <= threshold,
                        'quota_percent_insufficient')
            elif metric == 'remaining_tokens':
                require(type(threshold) is int and threshold > 0 and type(value) is int
                        and value >= threshold, 'quota_tokens_insufficient')
        reset = window.get('reset_at')
        require(finite(reset) and finite(now) and reset > now, 'quota_reset_expired_or_unknown')
        require(window.get('reset_basis') == 'observed_provider_schedule', 'quota_reset_inferred')
        # An elapsed reset does not earn replenishment. A fresh observed window is required.

    runtime = fact('runtime', ('account_sha256', 'model_id', 'snapshot_id', 'effort',
        'runtime_sha256', 'manifest_sha256', 'd_commit', 'd_blob', 'd_sha256'))
    require(runtime.get('account_sha256') == policy.get('account_sha256') and
            sha(runtime.get('account_sha256')), 'runtime_account_mismatch')
    for key in ('model_id', 'snapshot_id', 'effort', 'runtime_sha256', 'manifest_sha256'):
        require(runtime.get(key) == policy.get(key) and runtime.get(key) is not None,
                'runtime_' + key + '_mismatch')
    require(runtime.get('d_commit') == GOVERNING_COMMIT and runtime.get('d_blob') == GOVERNING_BLOB
            and runtime.get('d_sha256') == GOVERNING_SHA256, 'governing_d_mismatch')

    prerequisites = obj(record.get('prerequisites'), PREREQUISITES, 'prerequisites_schema')
    for name in PREREQUISITES:
        item = obj(prerequisites.get(name), ('status', 'receipt_sha256', 'manifest_sha256'),
                   'prerequisite_' + name + '_schema')
        require(item.get('status') == 'verified' and sha(item.get('receipt_sha256')) and
                item.get('manifest_sha256') == policy.get('manifest_sha256'),
                'prerequisite_' + name + '_unresolved')
    return {'synthetic_policy_pass': not errors, 'runnable': False, 'actual_readiness': False,
            'verdict': 'quarantined_synthetic_pass' if not errors else 'refused',
            'errors': sorted(errors),
            'dispatch_blockers': ['authoritative_dispatch_evidence_not_authenticated',
                                  'point_in_time_checks_are_not_spend_caps',
                                  'real_launcher_unconditionally_disabled']}
