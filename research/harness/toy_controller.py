"""Offline synthetic controller components. No provider, subprocess or live adapter."""
import argparse
import json
import os
from pathlib import Path
from preflight import finite, load_record, sha
from runner import Refusal, canonical, digest

CAP_SECONDS = 60
FRESH_SECONDS = 30
MARKER = 'TELEMETRY_OK'


def fresh(receipt, now, binding):
    return _fresh(receipt, now, binding, 10)


def fresh_instrumented(receipt, now, binding):
    """Prospective owner-approved ceiling for the pending instrumented toy only."""
    return _fresh(receipt, now, binding, 15)


def _fresh(receipt, now, binding, ceiling):
    keys = {'observed_at', 'binding', 'owner_match', 'chatgpt_only', 'credits',
            'reload_off', 'ordinary_usage_allowed', 'windows', 'evidence_sha256'}
    if not isinstance(receipt, dict) or set(receipt) != keys:
        raise Refusal('receipt_schema')
    stamp = receipt['observed_at']
    if not finite(now) or not finite(stamp) or not 0 <= now-stamp <= FRESH_SECONDS:
        raise Refusal('receipt_stale_or_nonfinite')
    if not sha(binding) or receipt['binding'] != binding or not sha(receipt['evidence_sha256']):
        raise Refusal('receipt_binding')
    if any(receipt[k] is not True for k in ('owner_match','chatgpt_only','reload_off','ordinary_usage_allowed')):
        raise Refusal('required_observation_unknown_or_false')
    if not finite(receipt['credits']) or receipt['credits'] != 0:
        raise Refusal('explicit_numeric_zero_required')
    # Proposed conservative percentage policy, not a token/spend guarantee.
    windows = receipt['windows']
    if not isinstance(windows, dict) or not windows:
        raise Refusal('windows_missing')
    for value in windows.values():
        if not isinstance(value, dict) or set(value) != {'used_percent','resets_at'}:
            raise Refusal('window_schema')
        if type(value['used_percent']) is not int or not 0 <= value['used_percent'] <= ceiling:
            raise Refusal('percentage_headroom')
        if not finite(value['resets_at']) or value['resets_at'] <= now+CAP_SECONDS:
            raise Refusal('reset_too_close_or_unknown')


def reserve(directory, binding):
    """Caller owns a fixed directory per authorization; never auto-remove marker."""
    path = Path(directory)/'attempt.reserved.json'
    if not sha(binding):
        raise Refusal('binding_invalid')
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise Refusal('attempt_already_reserved') from None
    with os.fdopen(fd, 'wb') as out:
        out.write(canonical({'binding':binding,'state':'reserved_no_replay'}))
        out.flush()
        os.fsync(out.fileno())
    if os.name != 'nt':
        fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    return path


def check_events(events, receipt):
    # Deliberately synthetic normalized schema; not a claimed native adapter.
    if not isinstance(events, list) or len(events) != 4:
        raise Refusal('event_inventory')
    start, end, final, usage = events
    if start != {'type':'tool_start','id':'one','command':'printf TELEMETRY_OK'}:
        raise Refusal('unexpected_action')
    if end != {'type':'tool_end','id':'one','exit_code':0,'stdout':MARKER,'stderr':''} or type(end.get('exit_code')) is not int:
        raise Refusal('marker_or_result')
    if final != {'type':'final','text':'DONE'}:
        raise Refusal('final_result')
    if not isinstance(usage, dict) or set(usage) != {'type','input','output','cached','reasoning'} or usage['type'] != 'usage':
        raise Refusal('usage_schema')
    if any(type(usage[k]) is not int or usage[k] < 0 for k in ('input','output','cached')):
        raise Refusal('usage_missing_or_invalid')
    if usage['cached'] > usage['input'] or (usage['reasoning'] is not None and
            (type(usage['reasoning']) is not int or usage['reasoning'] < 0)):
        raise Refusal('usage_inconsistent')
    if receipt != {'events_sha256':digest(canonical(events)), 'unique_tools':1, 'stdout':MARKER} or type(receipt.get('unique_tools')) is not int:
        raise Refusal('independent_receipt_mismatch')


def simulate(record, directory):
    if not isinstance(record, dict) or set(record) != {'kind','now','end','binding','pre','post','events','receipt','ambiguous'} or record['kind'] != 'synthetic':
        raise Refusal('synthetic_only')
    fresh(record['pre'], record['now'], record['binding'])
    reserve(directory, record['binding'])
    # Represents one send; there is intentionally no function capable of sending.
    request_count = 1
    if record['ambiguous'] is not False:
        raise Refusal('ambiguous_send_no_replay')
    if not finite(record['end']) or not 0 <= record['end']-record['now'] < CAP_SECONDS:
        raise Refusal('deadline_exceeded')
    check_events(record['events'], record['receipt'])
    fresh(record['post'], record['end'], record['binding'])
    if record['post']['observed_at'] < record['now']:
        raise Refusal('post_receipt_predates_attempt')
    if set(record['pre']['windows']) != set(record['post']['windows']):
        raise Refusal('window_inventory_changed')
    return {'synthetic_pass':True,'simulated_requests':request_count,'runnable':False}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=['simulate'])
    parser.add_argument('record',type=Path)
    parser.add_argument('--state-dir',required=True,type=Path)
    args=parser.parse_args()
    try:
        print(json.dumps(simulate(load_record(args.record.read_bytes()),args.state_dir),sort_keys=True))
        return 0
    except (Refusal,ValueError,OSError) as error:
        print(json.dumps({'runnable':False,'error':str(error) if isinstance(error,Refusal) else 'invalid_input_or_storage'}))
        return 2


if __name__=='__main__':
    raise SystemExit(main())
