"""Known fake app-server/process rehearsal only; never invokes Codex or a provider.

Uses runner.bounded_process and the previously tested Linux PID namespace boundary.
Run `python3 rehearse_supervision.py check` as controller in the disposable guest.
"""
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
import runner as h
import toy_native_adapter as adapter
from toy_controller import fresh, reserve
from test_toy_controller import example
from test_toy_native_adapter import native

SELF = str(Path(__file__).resolve())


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
        if message['method']=='thread/start':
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
            emit({'id':message['id'],'result':{'turn':{'id':'fake-turn'}}})
            events=native()
            if mode=='mismatch':events[0]['params']['threadId']='wrong'
            for event in events:emit(event)
            sys.exit(0)
        else:sys.exit(3)


def controller(mode):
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
        thread=None
        for i,method in enumerate(('thread/start','turn/start'),1):
            params=adapter.requests(thread)
            proc.stdin.write(json.dumps({'id':i,'method':method,'params':params})+'\n');proc.stdin.flush()
            line=proc.stdout.readline()
            if not line:sys.exit(4)  # ambiguous response: no replay
            response=json.loads(line)
            if response['id']!=i:raise h.Refusal('response_id')
            if i==1:thread=response['result']['thread']['id']
            else:turn=response['result']['turn']['id']
        events=[json.loads(line) for line in proc.stdout]
        verdict=adapter.validate_combined_proposal(events,thread,turn,synthetic_opt_in=True)
        fresh(record['post'],record['end'],record['binding'])
        emit(verdict)
    except (ValueError, KeyError, TypeError):
        sys.exit(5)
    # Intentionally leave the relay: outer supervisor must clean it on normal exit.


def check():
    assert sys.platform=='linux', 'requires disposable Linux controller'
    for mode in ('success','lost','malformed','mismatch','timeout','unknown_reload','stale','unknown_headroom'):
        with tempfile.TemporaryDirectory(prefix='egca-rehearsal-') as temporary:
            root=Path(temporary)
            argv=['unshare','--pid','--fork','--mount-proc',sys.executable,SELF,'controller',mode]
            result=h.bounded_process(argv,root,{'PATH':'/usr/bin:/bin'},.8 if mode=='timeout' else 5,root/'capture')
            if mode in ('unknown_reload','stale','unknown_headroom'):
                assert result['exit_code']==6 and not result['timeout']
                assert not (root/'requests.jsonl').exists() and not (root/'relay.pid').exists()
                assert not (root/'attempt.reserved.json').exists()
                emit({'mode':mode,'refused_before_process_or_submission':True})
                continue
            assert (root/'relay-positive').read_text()=='reachable'
            requests=[json.loads(line) for line in (root/'requests.jsonl').read_text().splitlines()]
            assert [r['method'] for r in requests]==['thread/start','turn/start']
            assert requests[0]['params']==adapter.requests()
            assert requests[1]['params']==adapter.requests('fake-thread')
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


if __name__=='__main__':
    action=sys.argv[1]
    if action=='check':check()
    elif action=='controller':controller(sys.argv[2])
    elif action=='server':server(sys.argv[2])
    elif action=='relay':relay()
    elif action=='linger':time.sleep(30)
    else:raise SystemExit('unknown static rehearsal action')
