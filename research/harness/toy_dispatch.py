"""Exact-run toy integration. No default dispatch; never used by the study runner.

Controller evidence is a reviewed observation, not cryptographic provider attestation.
Only the explicit dispatch CLI can start the fixed, separately reviewed route driver.
"""
import argparse
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
import runner as h
import toy_native_adapter as adapter
from toy_controller import fresh_instrumented as fresh, reserve
from rehearse_supervision import INITIALIZE, INITIALIZED, decode_frame, response
from phase_journal import PhaseJournal, mark
from lifecycle_recorder import PendingRecorder
from ack_diagnostics import DiagnosticFailure, journal_step

BASE = Path('/opt/egca-toy-instrumented')
ATTEMPT = Path('/controller/toy-attempt-instrumented-01')
BINARY = Path('/opt/codex/bin/codex')
CONFIG = Path('/session/codex/config.toml')
BINARY_SHA = '3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022'
CONFIG_SHA = 'cc17cdda3adcfb03b4db6035a8e8cfa3b7d6fb6f3420bfdd7f23382c346d1428'
CONTROLLER_PATH = '/usr/sbin:/usr/bin:/sbin:/bin'
BWRAP = Path('/opt/codex/codex-resources/bwrap')
BWRAP_SHA = '01fb705f067bd5365b63d8ad2323a61c8d007733ca5e649437e086f3fb9935d8'
BWRAP_WARNING = {'summary':
    'Codex could not find bubblewrap on PATH. Install bubblewrap with your OS package manager. '
    'See the sandbox prerequisites: https://developers.openai.com/codex/concepts/sandboxing#prerequisites. '
    'Codex will use the bundled bubblewrap in the meantime.', 'details':None}
FILES = ('toy_dispatch.py','toy_route.sh','runner.py','toy_controller.py',
         'toy_native_adapter.py','rehearse_supervision.py','preflight.py',
         'test_toy_controller.py','test_toy_native_adapter.py','phase_journal.py')


def binding(runtime):
    return h.digest(h.canonical(runtime))


def guard(record, exact_run, now):
    if exact_run != h.digest(h.canonical(record)):
        raise h.Refusal('exact_reviewed_invocation_required')
    if set(record)!={'kind','runtime','pre','ui','qualification'} or record['kind']!='one_resource_bounded_toy':
        raise h.Refusal('toy_record_schema')
    runtime=record['runtime']
    if set(runtime)!={'binary','config','files','proxy_config','prompt','model','effort','speed','cap_seconds'}:
        raise h.Refusal('runtime_schema')
    if (runtime['binary']!=BINARY_SHA or runtime['config']!=CONFIG_SHA or
        runtime['prompt']!=h.digest(adapter.PROMPT.encode()) or
        (runtime['model'],runtime['effort'],runtime['speed'])!=(adapter.MODEL,'medium','default') or
        type(runtime['cap_seconds']) is not int or runtime['cap_seconds']!=60 or
        set(runtime['files'])!=set(FILES)):
        raise h.Refusal('runtime_pin')
    from preflight import sha
    if not all(sha(v) for v in [runtime['proxy_config'],*runtime['files'].values()]):
        raise h.Refusal('runtime_digest')
    bound=binding(runtime)
    fresh(record['pre'],now,bound)
    ui=record['ui']
    if set(ui)!={'source','observed_at','binding','matched_account','reload_off'} or ui['source']!='owner_settings_usage':
        raise h.Refusal('owner_ui_schema')
    from preflight import finite
    if (not finite(ui['observed_at']) or not 0<=now-ui['observed_at']<=30 or
        ui['binding']!=bound or ui['matched_account'] is not True or ui['reload_off'] is not True):
        raise h.Refusal('fresh_matched_reload_observation_required')
    q=record['qualification']
    required={'runtime','tool_isolation','controller_route','integrations','session_separation','catalog'}
    if set(q)!=required or any(q[k] is not True for k in required):
        raise h.Refusal('qualification_missing')
    return bound


def runtime_check(record):
    runtime=record['runtime']
    paths={BINARY:runtime['binary'],CONFIG:runtime['config'],
           Path('/etc/squid/egca-egress.conf'):runtime['proxy_config']}
    paths.update({BASE/name:runtime['files'][name] for name in FILES})
    if any(path.is_symlink() or h.digest(path.read_bytes())!=sha for path,sha in paths.items()):
        raise h.Refusal('installed_runtime_mismatch')
    bundled_helper_check()


def bundled_helper_check():
    import stat
    if (BWRAP.is_symlink() or BWRAP.stat().st_uid!=0 or
        stat.S_IMODE(BWRAP.stat().st_mode)!=0o755 or h.digest(BWRAP.read_bytes())!=BWRAP_SHA):
        raise h.Refusal('bundled_helper_pin')


def startup_response(stream, identity, warning_state, methods=(), *, allow_warning=True):
    observed=[]
    allowed=('remoteControl/status/changed',*methods)
    if allow_warning:allowed=(*allowed,'configWarning')
    value=response(stream,identity,observed,allowed)
    for event in observed:
        if event['method']=='remoteControl/status/changed' and event['params'].get('status')!='disabled':
            raise h.Refusal('remote_control_not_disabled')
        if event['method']=='configWarning':
            if warning_state[0] or event['params']!=BWRAP_WARNING:
                raise h.Refusal('unexpected_or_duplicate_startup_warning')
            warning_state[0]=True
    return value,[e for e in observed if e['method'] not in ('remoteControl/status/changed','configWarning')]


def protocol(proc, record, exact_run, clock=time.time, journal=None):
    try:
        return _protocol(proc,record,exact_run,clock,journal)
    except DiagnosticFailure as exc:
        if journal is not None and exc.category!='journal_failure':
            if not any(row['phase']=='refused' for row in journal.records()):
                journal_step(lambda:journal.append('refused',exc.category))
        raise
    except Exception:
        if journal is not None:journal.refuse()
        raise


def _protocol(proc, record, exact_run, clock, journal):
    """One connection, one submission. The caller must already own the reservation."""
    guard(record,exact_run,clock())
    def send(frame):
        line=json.dumps(frame)+'\n'
        if proc.stdin.write(line)!=len(line):raise h.Refusal('short_local_write')
        proc.stdin.flush()
    warning_state=[False]
    def receive(identity, methods=()):
        return startup_response(proc.stdout,identity,warning_state,methods,allow_warning=identity!=2)
    send(INITIALIZE)
    initialized,_=receive(0)
    if '0.154.0' not in initialized.get('userAgent',''):raise h.Refusal('native_version')
    send(INITIALIZED)
    guard(record,exact_run,clock())
    mark(journal,'thread_write_intent')
    send({'id':1,'method':'thread/start','params':adapter.requests()})
    mark(journal,'thread_flushed')
    value,notices=receive(1,('thread/started',))
    thread=value['thread']['id']
    if not isinstance(thread,str) or not thread:raise h.Refusal('thread_identity')
    if any(n['params'].get('thread',{}).get('id')!=thread for n in notices):raise h.Refusal('thread_notice')
    mark(journal,'thread_acknowledged')
    guard(record,exact_run,clock())
    recorder=PendingRecorder(thread,2,journal)
    journal_step(lambda:mark(journal,'turn_write_intent'))
    send({'id':2,'method':'turn/start','params':adapter.requests(thread)})
    journal_step(lambda:mark(journal,'turn_flushed'))
    def read_turn_frame():
        line=proc.stdout.readline(16385)
        if not line:raise DiagnosticFailure('local_eof')
        if len(line)>16384 or not line.endswith('\n'):raise DiagnosticFailure('unexpected_envelope')
        try:return line,decode_frame(line)
        except Exception:raise DiagnosticFailure('unexpected_envelope') from None
    events=[]
    while recorder.bound is None:
        line,frame=read_turn_frame()
        if 'id' in frame or frame.get('method') in ('turn/started','turn/completed'):
            recorder.feed(line)
            if recorder.rejected:raise DiagnosticFailure('rpc_error')
        elif set(frame)=={'method','params'} and isinstance(frame['params'],dict):
            if frame['method']=='remoteControl/status/changed':
                if frame['params'].get('status')!='disabled':raise h.Refusal('remote_control_not_disabled')
            elif frame['method']=='item/started' and not events:
                events.append(frame)
            else:raise DiagnosticFailure('unexpected_notification')
        else:raise DiagnosticFailure('unexpected_envelope')
    turn=recorder.bound.turn
    if recorder.bound.terminal is not None:raise h.Refusal('incomplete_native_receipt')
    tool_delta='';final_delta='';final_delta_id=None
    def partial():
        try:adapter._validate_native(events,thread,turn)
        except h.Refusal as exc:
            if str(exc)!='incomplete_native_receipt':raise
    partial()
    while not events or events[-1]['method']!='turn/completed':
        line,event=read_turn_frame()
        if set(event)!={'method','params'}:raise h.Refusal('unexpected_frame')
        method,params=event['method'],event['params']
        if not isinstance(params,dict):raise h.Refusal('notification_params')
        if method in ('turn/started','turn/completed'):
            recorder.feed(line)
            if method=='turn/started':continue
        if method in ('item/commandExecution/outputDelta','item/agentMessage/delta'):
            if (set(params)!={'threadId','turnId','itemId','delta'} or
                params['threadId']!=thread or params['turnId']!=turn or not isinstance(params['delta'],str)):
                raise h.Refusal('output_delta_binding')
            if method=='item/commandExecution/outputDelta':
                if not events or params['itemId']!=events[0]['params']['item']['id']:
                    raise h.Refusal('tool_delta_identity')
                tool_delta+=params['delta']
                if not 'TELEMETRY_OK'.startswith(tool_delta):raise h.Refusal('tool_delta_output')
            else:
                if final_delta_id is not None and final_delta_id!=params['itemId']:raise h.Refusal('final_delta_identity')
                final_delta_id=params['itemId'];final_delta+=params['delta']
                if not 'DONE'.startswith(final_delta):raise h.Refusal('final_delta_output')
            continue
        events.append(event)
        partial()  # Unknown actions/events refuse immediately, not after completion.
        if len(events)>32:raise h.Refusal('event_inventory_limit')
    if recorder.finish()['terminal_outcome']!='completed':raise h.Refusal('turn_failed_or_mismatch')
    verdict=adapter.validate_combined_proposal(events,thread,turn,synthetic_opt_in=True)
    if tool_delta and tool_delta!='TELEMETRY_OK':raise h.Refusal('incomplete_tool_delta')
    if final_delta_id is not None:
        final=[e['params']['item'] for e in events if e['method']=='item/completed' and e['params']['item']['type']=='agentMessage'][0]
        if final_delta!='DONE' or final_delta_id!=final['id']:raise h.Refusal('incomplete_final_delta')
    mark(journal,'telemetry_validated')
    # A whitelist of normalized fields only; no raw messages, IDs or diagnostics.
    return {k:verdict[k] for k in ('usage','combined_output','stdout','stderr',
                                  'independent_tool_stream_proof','evidence_policy')}


def client_exchange(proc, record, exact, journal=None, clock=time.time, *, exchange_protocol=protocol):
    """Exchange under the caller's whole-tree watchdog; cleanup does not depend on logging."""
    try:
        mark(journal,'native_started')
        result=exchange_protocol(proc,record,exact,clock,journal)
        proc.stdin.close()
        if proc.wait(timeout=3)!=0:raise h.Refusal('client_exit')
        # A size limit is not a time limit: descendants can still hold the pipe.
        # The outer watchdog must cover this EOF check and all cleanup.
        if proc.stdout.readline(16385):raise DiagnosticFailure('unexpected_notification')
        return result
    except Exception:
        if journal is not None:journal.refuse()
        raise
    finally:
        try:mark(journal,'client_cleanup_started')
        finally:
            cleaned=False
            try:
                if proc.poll() is None:proc.kill();proc.wait(timeout=3)
                cleaned=True
            finally:
                try:
                    for stream in (proc.stdin,proc.stdout):stream.close()
                finally:mark(journal,'client_cleanup_complete' if cleaned else 'client_cleanup_failed')


def worker():
    raise h.Refusal('live_toy_closed_consumed_authorization')


def instrumented_worker():
    if os.readlink('/proc/self/fd/4')!=str(ATTEMPT/'phases.jsonl'):
        raise h.Refusal('controller_journal_descriptor')
    _journaled_worker(PhaseJournal.inherited(4))


def _journaled_worker(journal):
    try:
        mark(journal,'worker_entered')
        return _worker(journal)
    except Exception:
        journal.refuse()
        raise
    finally:journal.close()


def _worker(journal):
    # fd 3 is opened by the root route driver before privilege reduction.
    if os.getuid()!=65534 or socket.if_nameindex()!=[(1,'lo')]:
        raise h.Refusal('worker_boundary')
    import stat
    metadata=os.fstat(3)
    if (os.readlink('/proc/self/fd/3')!=str(ATTEMPT/'evidence.json') or
        metadata.st_uid!=0 or stat.S_IMODE(metadata.st_mode)!=0o600 or not stat.S_ISREG(metadata.st_mode)):
        raise h.Refusal('controller_evidence_descriptor')
    with os.fdopen(3) as stream:record=json.load(stream)
    exact=h.digest(h.canonical(record))
    guard(record,exact,time.time())
    if h.digest(BINARY.read_bytes())!=BINARY_SHA or h.digest(CONFIG.read_bytes())!=CONFIG_SHA:
        raise h.Refusal('worker_runtime_pin')
    bundled_helper_check()
    proc=subprocess.Popen([str(BINARY),'app-server','--strict-config','--listen','stdio://'],
                          stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
                          text=True,close_fds=True,cwd='/work')
    result=client_exchange(proc,record,exact,journal)
    print(json.dumps(dict(result,status='awaiting_fresh_post_observations',runnable=False)),flush=True)


def dispatch(record, exact_run):
    raise h.Refusal('live_toy_closed_consumed_authorization')


def controller_boundary():
    if sys.platform!='linux' or os.getuid()!=0 or Path('/mnt/c/Windows').exists():
        raise h.Refusal('dedicated_guest_controller_required')
    import stat
    if (not ATTEMPT.is_dir() or ATTEMPT.is_symlink() or ATTEMPT.stat().st_uid!=0 or
        stat.S_IMODE(ATTEMPT.stat().st_mode)!=0o700):raise h.Refusal('fixed_controller_directory_required')


def dispatch_instrumented(record, exact_run):
    bound=guard(record,exact_run,time.time())
    controller_boundary()
    runtime_check(record)
    relay=Path('/egca-relay/provider.sock')
    listeners=subprocess.run(['ss','-H','-ltn','sport = :38491'],capture_output=True)
    if relay.exists() or relay.is_symlink() or listeners.returncode!=0 or listeners.stdout:
        raise h.Refusal('route_already_in_use')
    if any(ATTEMPT.iterdir()):raise h.Refusal('fresh_attempt_directory_required')
    reserve(ATTEMPT,bound)  # Never cleared, even when startup fails or response is lost.
    evidence=ATTEMPT/'evidence.json'
    h.write_new(evidence,h.canonical(record));evidence.chmod(0o600)
    journal=PhaseJournal.create(ATTEMPT/'phases.jsonl')
    try:
        mark(journal,'controller_started')
        result=h.bounded_process(['unshare','--pid','--fork','--mount-proc','/bin/sh',str(BASE/'toy_route.sh')],
                                 ATTEMPT,{'PATH':CONTROLLER_PATH},60,ATTEMPT/'capture')
    finally:
        try:
            try:mark(journal,'cleanup_started')
            finally:
                cleaned=False
                try:
                    if relay.exists():
                        if relay.is_symlink() or not relay.is_socket() or relay.stat().st_uid!=0:raise h.Refusal('relay_cleanup_identity')
                        relay.unlink()
                    listeners=subprocess.run(['ss','-H','-ltn','sport = :38491'],capture_output=True)
                    if listeners.returncode!=0 or listeners.stdout:raise h.Refusal('relay_cleanup_unverified')
                    cleaned=True
                finally:mark(journal,'cleanup_complete' if cleaned else 'cleanup_failed')
        finally:journal.close()
    if result['timeout'] or result['exit_code']!=0:
        return {'runnable':False,'status':'consumed_no_retry','timeout':result['timeout']}
    # Reopen only the fixed controller-owned journal after process cleanup.
    descriptor=os.open(ATTEMPT/'phases.jsonl',os.O_RDWR)
    journal=None
    try:
        journal=PhaseJournal.inherited(descriptor)
        phases=[row['phase'] for row in journal.records()]
        expected=['controller_started','worker_entered','native_started','thread_write_intent',
                  'thread_flushed','thread_acknowledged','turn_write_intent','turn_flushed',
                  'turn_acknowledged','terminal_observed','telemetry_validated',
                  'client_cleanup_started','client_cleanup_complete','cleanup_started','cleanup_complete']
        if phases!=expected:raise h.Refusal('journal_success_inventory')
        value=json.loads((ATTEMPT/'capture'/'stdout.raw').read_text())
        validate_worker_receipt(value)
        outcome=dict(value,watchdog_elapsed_seconds=result['elapsed_seconds'],binding=bound,finished_at=time.time())
        h.write_new(ATTEMPT/'outcome.json',h.canonical(outcome))
        return value
    except Exception:
        if journal is not None:journal.refuse()
        raise
    finally:os.close(descriptor)


def validate_worker_receipt(value):
    fixed={'combined_output':'TELEMETRY_OK','stdout':None,'stderr':None,
           'independent_tool_stream_proof':False,'evidence_policy':'toy_combined_output_v1',
           'status':'awaiting_fresh_post_observations','runnable':False}
    if (not isinstance(value,dict) or set(value)!=set(fixed)|{'usage'} or
        any(type(value[k]) is not type(v) or value[k]!=v for k,v in fixed.items())):
        raise h.Refusal('worker_receipt')
    u=value['usage'];fields={'inputTokens','outputTokens','cachedInputTokens','reasoningOutputTokens','totalTokens'}
    if (not isinstance(u,dict) or not fields<=set(u) or set(u)-fields-{'cacheWriteInputTokens'} or
        any(type(v) is not int or v<0 for v in u.values()) or
        u['cachedInputTokens']>u['inputTokens'] or u['totalTokens']!=u['inputTokens']+u['outputTokens']):
        raise h.Refusal('worker_usage')


def finalize(record, exact_run):
    bound=guard(record,exact_run,time.time())
    outcome=json.loads((ATTEMPT/'outcome.json').read_text())
    if (outcome.get('binding')!=bound or outcome.get('status')!='awaiting_fresh_post_observations' or
        record['pre']['observed_at']<outcome['finished_at'] or record['ui']['observed_at']<outcome['finished_at']):
        raise h.Refusal('post_observations_not_bound_after_cleanup')
    h.write_new(ATTEMPT/'post.json',h.canonical(record))
    return {'runnable':False,'toy_receipt_qualified':True,'study_readiness':False,
            'separate_streams_known':False}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('command',choices=('dispatch','finalize','worker','dispatch-instrumented','worker-instrumented'))
    parser.add_argument('--evidence',type=Path)
    parser.add_argument('--reviewed-exact-run')
    args=parser.parse_args()
    try:
        if args.command=='worker':worker();return 0
        if args.command=='worker-instrumented':instrumented_worker();return 0
        if args.evidence is None or args.reviewed_exact_run is None:
            raise h.Refusal('explicit_reviewed_invocation_required')
        operation={'dispatch':dispatch,'dispatch-instrumented':dispatch_instrumented,'finalize':finalize}[args.command]
        result=operation(json.loads(args.evidence.read_text()),args.reviewed_exact_run)
        print(json.dumps(result));return 2  # Post evidence always outstanding here.
    except Exception:
        # Never echo provider messages, account fields, paths or arbitrary exception text.
        print(json.dumps({'runnable':False,'status':'refused_or_consumed_no_retry'}));return 2


if __name__=='__main__':sys.exit(main())
