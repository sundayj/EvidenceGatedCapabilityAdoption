"""Fake submission rehearsal and separately gated signed-out native no-turn check.

Uses runner.bounded_process and the previously tested Linux PID namespace boundary.
Run `python3 rehearse_supervision.py check` as controller in the disposable guest.
"""
import json
import os
import re
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
import runner as h
import toy_native_adapter as adapter
from preflight import load_record
from toy_controller import fresh, reserve
from test_toy_controller import example
from test_toy_native_adapter import native

SELF = str(Path(__file__).resolve())
INITIALIZE = {'id':0,'method':'initialize','params':{
    'clientInfo':{'name':'egca_offline_check','version':'1'},
    'capabilities':{'experimentalApi':True}}}
INITIALIZED = {'method':'initialized'}
ACCOUNT = {'id':3,'method':'account/read','params':{'refreshToken':False}}
CONFIG = {'id':4,'method':'config/read','params':{'includeLayers':False}}


def send_frame(proc, frame, *, real=False):
    # No flag or caller-supplied authorization enables native thread/turn sends.
    if real and frame not in (INITIALIZE, INITIALIZED, ACCOUNT, CONFIG):
        adapter.dispatch_live()
    proc.stdin.write(json.dumps(frame)+'\n');proc.stdin.flush()


def decode_frame(line):
    # Reuse the strict preflight JSON loader before identity correlation.
    frame=load_record(line)
    if not isinstance(frame,dict):raise h.Refusal('frame_schema')
    # Pinned server adds transport timing to notifications; not a tool receipt.
    if 'emittedAtMs' in frame:
        stamp=frame.pop('emittedAtMs')
        if type(stamp) is not int or stamp<0:raise h.Refusal('invalid_emission_timestamp')
    return frame


def response(stream, expected_id, notifications, allowed=()):
    while True:
        line=stream.readline()
        if not line:raise h.Refusal('lost_response_no_replay')
        frame=decode_frame(line)
        if 'method' in frame:
            if set(frame)!={'method','params'} or frame['method'] not in allowed or not isinstance(frame['params'],dict):
                method=frame.get('method')
                label=method if isinstance(method,str) and re.fullmatch('[A-Za-z/_]{1,80}',method) else 'invalid_method'
                shape=','.join(sorted(k for k in frame if re.fullmatch('[A-Za-z_]{1,40}',k)))
                raise h.Refusal('unexpected_notification_or_server_request:'+label+':'+shape+':'+type(frame.get('params')).__name__)
            notifications.append(frame)
            continue
        if set(frame)!={'id','result'} or type(frame['id']) is not int or frame['id']!=expected_id:
            raise h.Refusal('response_error_or_id')
        return frame['result']


def emit(value):
    print(json.dumps(value), flush=True)


def relay():
    sock = socket.socket(socket.AF_UNIX)
    sock.bind('relay.sock'); sock.listen()
    Path('relay.pid').write_text(str(os.getpid()))
    while True:
        connection,_ = sock.accept()
        connection.sendall(b'FAKE_RELAY'); connection.close()


def server(mode):
    Path('server.pid').write_text(str(os.getpid()))
    for line in sys.stdin:
        message=json.loads(line)
        with open('requests.jsonl','a') as log:
            log.write(json.dumps(message)+'\n');log.flush();os.fsync(log.fileno())
        if message['method']=='initialize':
            emit({'id':0,'result':{'userAgent':'fake-codex/0.154.0'}})
        elif message['method']=='initialized':continue
        elif message['method']=='thread/start':
            emit({'id':message['id'],'result':{'thread':{'id':'fake-thread'}}})
        elif message['method']=='turn/start':
            if mode=='malformed':
                print('{invalid', flush=True)
                sys.exit(0)
            if mode in ('timeout','lost'):
                if mode=='lost':sys.exit(0)
                # Escape the process group to exercise PID-namespace containment.
                child=subprocess.Popen([sys.executable,SELF,'linger'],start_new_session=True)
                Path('descendant.pid').write_text(str(child.pid))
                time.sleep(30)
            events=native()
            if mode=='mismatch':events[0]['params']['threadId']='wrong'
            emit(dict(events[0],emittedAtMs=0))  # Notification before response.
            from test_toy_dispatch import start, turn_reply
            emit(start())
            emit(turn_reply())
            for event in events[1:]:emit(event)
            sys.exit(0)
        else:sys.exit(3)


def controller(mode):
    use_dispatch=mode.startswith('dispatch-')
    if use_dispatch:mode=mode.removeprefix('dispatch-')
    record=example()  # Explicit synthetic observations, never account evidence.
    if mode=='unknown_reload':record['pre']['reload_off']=None
    if mode=='stale':record['pre']['observed_at']=0
    if mode=='unknown_headroom':record['pre']['windows']={}
    try:
        fresh(record['pre'],record['now'],record['binding'])
        reserve(Path.cwd(),record['binding'])
    except h.Refusal:
        sys.exit(6)
    subprocess.Popen([sys.executable,SELF,'relay'])
    deadline=time.monotonic()+2
    while not Path('relay.sock').exists():
        if time.monotonic()>deadline:raise RuntimeError('relay_not_ready')
        time.sleep(.01)
    sock=socket.socket(socket.AF_UNIX);sock.connect('relay.sock')
    assert sock.recv(32)==b'FAKE_RELAY';sock.close()
    Path('relay-positive').write_text('reachable')
    proc=subprocess.Popen([sys.executable,SELF,'server',mode],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    try:
        if use_dispatch:
            import toy_dispatch
            from test_toy_dispatch import evidence
            record=evidence()
            verdict=toy_dispatch.protocol(proc,record,h.digest(h.canonical(record)),lambda:100)
            emit(dict(verdict,approved=False,runnable=False))
            return
        send_frame(proc,INITIALIZE)
        response(proc.stdout,0,[])
        send_frame(proc,INITIALIZED)
        thread=None
        events=[]
        for i,method in enumerate(('thread/start','turn/start'),1):
            params=adapter.requests(thread)
            send_frame(proc,{'id':i,'method':method,'params':params})
            result=response(proc.stdout,i,events,('item/started','turn/started'))
            if i==1:thread=result['thread']['id']
            else:turn=result['turn']['id']
        events.extend(decode_frame(line) for line in proc.stdout)
        events=[event for event in events if event['method']!='turn/started']
        verdict=adapter.validate_combined_proposal(events,thread,turn,synthetic_opt_in=True)
        fresh(record['post'],record['end'],record['binding'])
        emit(verdict)
    except h.Refusal as exc:
        sys.exit(4 if str(exc) in ('lost_response_no_replay','local_eof') else 5)
    except (ValueError, KeyError, TypeError):
        sys.exit(5)
    # Intentionally leave the relay: outer supervisor must clean it on normal exit.


def check(dispatch=False):
    assert sys.platform=='linux', 'requires disposable Linux controller'
    for mode in ('success','lost','malformed','mismatch','timeout','unknown_reload','stale','unknown_headroom'):
        with tempfile.TemporaryDirectory(prefix='egca-rehearsal-') as temporary:
            root=Path(temporary)
            argv=['unshare','--pid','--fork','--mount-proc',sys.executable,SELF,'controller',('dispatch-' if dispatch else '')+mode]
            result=h.bounded_process(argv,root,{'PATH':'/usr/bin:/bin'},.8 if mode=='timeout' else 5,root/'capture')
            if mode in ('unknown_reload','stale','unknown_headroom'):
                assert result['exit_code']==6 and not result['timeout']
                assert not (root/'requests.jsonl').exists() and not (root/'relay.pid').exists()
                assert not (root/'attempt.reserved.json').exists()
                emit({'mode':mode,'refused_before_process_or_submission':True})
                continue
            assert (root/'relay-positive').read_text()=='reachable'
            requests=[json.loads(line) for line in (root/'requests.jsonl').read_text().splitlines()]
            assert requests[:2]==[INITIALIZE,INITIALIZED]
            assert [r['method'] for r in requests]==['initialize','initialized','thread/start','turn/start']
            assert requests[2]['params']==adapter.requests()
            assert requests[3]['params']==adapter.requests('fake-thread')
            assert result['timeout']==(mode=='timeout')
            if mode=='timeout':
                assert int((root/'descendant.pid').read_text()) > 0
            if mode!='timeout':assert result['exit_code']=={'success':0,'lost':4,'malformed':5,'mismatch':5}[mode]
            if mode=='success':
                verdict=json.loads((root/'capture'/'stdout.raw').read_text())
                assert verdict['stdout'] is None and verdict['stderr'] is None
                assert verdict['approved'] is False and verdict['runnable'] is False
            sock=socket.socket(socket.AF_UNIX);sock.settimeout(.3)
            try:
                sock.connect(str(root/'relay.sock'))
                raise AssertionError('relay_survived')
            except (ConnectionRefusedError,FileNotFoundError):pass
            finally:sock.close()
            # PID namespace exits with all children, including setsid child.
            # Namespace PIDs cannot safely be compared to host PIDs.
            time.sleep(.1)
            survivor=subprocess.run(['pgrep','-f',SELF+' (relay|server|linger)'],capture_output=True)
            assert survivor.returncode==1,'rehearsal_child_survived'
            original=(root/'requests.jsonl').read_bytes()
            replay=h.bounded_process(argv,root,{'PATH':'/usr/bin:/bin'},5,root/'replay')
            assert replay['exit_code']==6 and not replay['timeout']
            assert (root/'requests.jsonl').read_bytes()==original
            emit({'mode':mode,'one_fake_turn_submission':True,'timeout':result['timeout'],
                  'relay_positive_then_denied':True,'descendants_absent':True,
                  'reentry_refused':True, 'watchdog_elapsed_seconds':result['elapsed_seconds'],
                  'real_model_invoked':False,'independent_tool_stream_proof':False})


def native_no_turn():
    """Only invoked under outer supervisor with empty HOME and network namespace."""
    import hashlib
    if socket.if_nameindex()!=[(1,'lo')]:
        raise h.Refusal('requires_isolated_network_namespace')
    binary=Path('/opt/codex/bin/codex')
    if hashlib.sha256(binary.read_bytes()).hexdigest()!='3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022':
        raise h.Refusal('binary_pin')
    home=Path.cwd()/'empty-home';home.mkdir()
    (home/'codex').mkdir()
    env={'PATH':'/usr/bin:/bin','HOME':str(home),'CODEX_HOME':str(home/'codex')}
    with open('native-diagnostics.raw','wb') as diagnostic:
        proc=subprocess.Popen([str(binary),'app-server','--listen','stdio://'],env=env,
                              stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=diagnostic,text=True)
        notifications=[]
        allowed=('configWarning','remoteControl/status/changed')
        send_frame(proc,INITIALIZE,real=True)
        initialized=response(proc.stdout,0,notifications,allowed)
        if '0.154.0' not in initialized.get('userAgent',''):raise h.Refusal('version_mismatch')
        send_frame(proc,INITIALIZED,real=True)
        send_frame(proc,ACCOUNT,real=True)
        account=response(proc.stdout,3,notifications,allowed)
        if account.get('account','missing') is not None:raise h.Refusal('not_signed_out')
        send_frame(proc,CONFIG,real=True)
        config=response(proc.stdout,4,notifications,allowed)
        if not isinstance(config.get('config'),dict):raise h.Refusal('config_metadata_missing')
        remote=[n for n in notifications if n['method']=='remoteControl/status/changed']
        if not remote or any(n['params'].get('status')!='disabled' for n in remote):
            raise h.Refusal('remote_control_not_verified_disabled')
        proc.stdin.close()
        if proc.wait(timeout=3)!=0:raise h.Refusal('native_exit')
    emit({'native_version':'0.154.0','signed_out':True,'config_read':True,
          'notifications_observed':len(notifications),'thread_or_turn_sent':False,
          'config_warning_count':sum(n['method']=='configWarning' for n in notifications),
          'configuration_qualified':False,
          'remote_control_disabled':True,
          'native_clean_exit':True,'live_gate_open':False})


def check_native():
    with tempfile.TemporaryDirectory(prefix='egca-no-turn-') as temporary:
        root=Path(temporary)
        argv=['unshare','--net','--pid','--fork','--mount-proc',sys.executable,SELF,'native-no-turn']
        result=h.bounded_process(argv,root,{'PATH':'/usr/bin:/bin'},15,root/'capture')
        if result['exit_code']!=0 or result['timeout']:
            detail=(root/'capture'/'stdout.raw').read_text()
            emit({'native_no_turn_pass':False,'timeout':result['timeout'],'exit_code':result['exit_code'],
                  'sanitized_check_result':json.loads(detail) if detail else None})
            raise h.Refusal('native_no_turn_failed')
        verdict=json.loads((root/'capture'/'stdout.raw').read_text())
        survivor=subprocess.run(['pgrep','-f','^/opt/codex/bin/codex app-server --listen stdio://$'],capture_output=True)
        if survivor.returncode!=1:raise h.Refusal('native_survivor_or_inventory_error')
        emit(dict(verdict,descendants_absent=True,watchdog_elapsed_seconds=result['elapsed_seconds']))


if __name__=='__main__':
    action=sys.argv[1]
    if action=='check':check()
    elif action=='check-dispatch':check(dispatch=True)
    elif action=='check-native':check_native()
    elif action=='native-no-turn':
        try:native_no_turn()
        except h.Refusal as exc:
            emit({'refusal':str(exc)});sys.exit(2)
        except Exception as exc:
            emit({'error_type':type(exc).__name__});sys.exit(2)
    elif action=='controller':controller(sys.argv[2])
    elif action=='server':server(sys.argv[2])
    elif action=='relay':relay()
    elif action=='linger':time.sleep(30)
    else:raise SystemExit('unknown static rehearsal action')
