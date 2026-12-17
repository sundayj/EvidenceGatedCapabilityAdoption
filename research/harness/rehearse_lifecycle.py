"""Offline fixed fake client through the launcher's existing supervisors."""
import ctypes,json,os,subprocess,sys,tempfile,time
from pathlib import Path
import runner as h
from phase_journal import PhaseJournal
from ack_diagnostics import DiagnosticFailure
from test_toy_dispatch import evidence, start, turn_reply
from test_toy_native_adapter import native
import toy_dispatch as dispatch
SELF=str(Path(__file__).resolve())
MODES=('response_first','event_first','missing','after_ack','failed','malformed','foreign','rejected','conflicting','bad_id','duplicate_rpc_id','duplicate_turn_id','journal_intent','journal_ack','trailing_frame','stdout_held','stall')
TERMINAL_MODES=('response_first','event_first','trailing_frame','stdout_held')
STALL_MODES=('stall','stdout_held')

def server(mode, *, thread_snapshot=None):
    for line in sys.stdin:
        frame=json.loads(line)
        method=frame['method']
        if method=='initialize':
            print(json.dumps({'id':0,'result':{'userAgent':'fake-codex/0.154.0'}}),flush=True)
            continue
        if method=='initialized':continue
        with open('submission-count','a') as f:f.write('thread\n' if method=='thread/start' else 'turn\n')
        if method=='thread/start':
            if thread_snapshot is not None:assert frame['params']['ephemeral'] is False
            print(json.dumps({'id':1,'result':{'thread':thread_snapshot if thread_snapshot is not None else {'id':'fake-thread'}}}),flush=True)
            continue
        assert method=='turn/start'
        if mode=='stall':
            Path('stalled-child-ready').write_text('ready')
            time.sleep(30)
        if mode=='malformed':print('{bad',flush=True);return
        if mode=='rejected':
            print(json.dumps({'id':2,'error':{'code':-1,'message':'synthetic'}}),flush=True);return
        reply=turn_reply();started=start();events=native()
        if mode=='foreign':started['params']['threadId']='foreign'
        if mode=='conflicting':reply['result']['turn']['id']='conflicting'
        if mode=='bad_id':reply['result']['turn']['id']={}
        if mode=='failed':events[-1]['params']['turn']['status']='failed'
        if mode=='missing':frames=[started]
        elif mode in ('event_first','foreign','conflicting'):frames=[started,reply,*events]
        elif mode=='after_ack':frames=[reply]
        else:frames=[reply,started,*events]
        for value in frames:
            line=json.dumps(value)
            if value is reply and mode=='duplicate_rpc_id':line=line.replace('{"id": 2,','{"id": 99, "id": 2,',1)
            if value is reply and mode=='duplicate_turn_id':line=line.replace('"id": "fake-turn"','"id": "competing", "id": "fake-turn"',1)
            try:print(line,flush=True)
            except BrokenPipeError:return
        if mode=='trailing_frame':print(json.dumps({'method':'unexpected/trailing','params':{}}),flush=True)
        if mode=='stdout_held':
            # Direct child returns normally; its inert descendant inherits only
            # the stdout pipe and outlives the watchdog deadline.
            subprocess.Popen([sys.executable,SELF,'stdout-holder'],stdin=subprocess.DEVNULL,
                             stdout=sys.stdout,stderr=subprocess.DEVNULL,start_new_session=os.name!='nt')
            deadline=time.monotonic()+2
            while not Path('stdout-holder-ready').exists():
                if time.monotonic()>deadline:raise RuntimeError('stdout_holder_start')
                time.sleep(.01)
        return


def stdout_holder():
    import stat
    assert stat.S_ISFIFO(os.fstat(sys.stdout.fileno()).st_mode),'stdout_not_pipe'
    Path('stdout-holder-ready').write_text('ready')
    time.sleep(30)


def controller(mode):
    if os.name=='nt' and mode in STALL_MODES:start_relay()
    with (Path.cwd()/'client-stderr').open('wb') as err:
        p=subprocess.Popen([sys.executable,SELF,'server',mode],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err,text=True,close_fds=True)
        # Observe the real direct child wait (no fabricated return code).
        if mode in ('stdout_held','trailing_frame'):
            wait=p.wait
            def observed_wait(*args,**kwargs):
                code=wait(*args,**kwargs)
                if code==0:Path('direct-child-exited').write_text('clean')
                return code
            p.wait=observed_wait
        j=PhaseJournal.create(Path.cwd()/'journal')
        try:
            append=j.append
            def inject(phase,reason='none'):
                if (mode,phase) in (('journal_intent','turn_write_intent'),('journal_ack','turn_acknowledged')):
                    raise OSError('synthetic_journal_failure')
                append(phase,reason)
            j.append=inject
            record=evidence()
            try:
                dispatch.client_exchange(p,record,h.digest(h.canonical(record)),j,lambda:100)
                verdict='telemetry_validated'
            except DiagnosticFailure as exc:verdict=exc.category
            except Exception:verdict='refused'
            print(json.dumps({'verdict':verdict,'provider_admission_known':False,'runnable':False}),flush=True)
        finally:j.close()


def verify_receipt(root,mode,stalled):
    records=[json.loads(line) for line in (root/'journal').read_text().splitlines()]
    phases=[r['phase'] for r in records]
    expected_turn=mode!='journal_intent'
    assert (root/'submission-count').read_text().splitlines()==(['thread','turn'] if expected_turn else ['thread'])
    assert ('turn_write_intent' in phases)==expected_turn
    assert ('turn_flushed' in phases)==expected_turn
    bound=mode in (*TERMINAL_MODES,'after_ack','failed')
    assert ('turn_acknowledged' in phases)==bound
    assert ('turn_candidate_observed' in phases)==(mode in ('event_first','missing','conflicting'))
    assert ('turn_started_observed' in phases)==(mode in (*TERMINAL_MODES,'failed'))
    assert ('terminal_completed' in phases)==(mode in TERMINAL_MODES)
    assert ('terminal_failed' in phases)==(mode=='failed')
    assert ('telemetry_validated' in phases)==(mode in TERMINAL_MODES)
    ordered=['turn_write_intent','turn_flushed','turn_candidate_observed','turn_acknowledged',
             'turn_started_observed','terminal_completed','terminal_failed','telemetry_validated']
    observed=[phases.index(phase) for phase in ordered if phase in phases]
    assert observed==sorted(observed), 'receipt_phase_order'
    assert all(phases.count(phase)<=1 for phase in ordered)
    if not stalled:
        receipt=json.loads((root/'capture'/'stdout.raw').read_text())
        expected={'response_first':'telemetry_validated','event_first':'telemetry_validated',
                  'missing':'local_eof','after_ack':'local_eof','failed':'refused',
                  'malformed':'unexpected_envelope','foreign':'unexpected_envelope',
                  'rejected':'rpc_error','conflicting':'unexpected_envelope','bad_id':'invalid_result_shape',
                  'duplicate_rpc_id':'unexpected_envelope','duplicate_turn_id':'unexpected_envelope',
                  'journal_intent':'journal_failure','journal_ack':'journal_failure',
                  'trailing_frame':'unexpected_notification'}
        assert receipt=={'verdict':expected[mode],'provider_admission_known':False,'runnable':False},receipt
        assert phases[-2:]==['client_cleanup_started','client_cleanup_complete']
    if mode in ('trailing_frame','stdout_held'):
        assert (root/'direct-child-exited').read_text()=='clean'
        if mode=='trailing_frame':
            assert any(r['phase']=='refused' and r['reason']=='post_validation' for r in records)
        else:
            assert (root/'stdout-holder-ready').read_text()=='ready'
            assert not (root/'capture'/'stdout.raw').read_bytes(),'unexpected_final_worker_receipt'
            assert 'client_cleanup_started' not in phases,'worker_still_blocked_before_cleanup'
    assert all(set(r)=={'phase','reason','monotonic_ms'} for r in records)
    assert all(x not in (root/'journal').read_text() for x in ('fake-thread','fake-turn','synthetic','input','TELEMETRY_OK','DONE'))


def check():
    if os.name!='nt':raise h.Refusal('windows_supervisor_check_only')
    from ctypes import wintypes as w
    original=h.WindowsJob
    handles=[];positive=[];released=[];base_closed=[]
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    kernel.OpenProcess.argtypes=[w.DWORD,w.BOOL,w.DWORD];kernel.OpenProcess.restype=w.HANDLE
    kernel.WaitForSingleObject.argtypes=[w.HANDLE,w.DWORD]
    kernel.CloseHandle.argtypes=[w.HANDLE]
    class ObservedJob(original):
        def close(self):
            try:
                if self.handle:
                    # Inspect actual job membership before its last handle closes.
                    class Members(ctypes.Structure):
                        _fields_=[('assigned',w.DWORD),('count',w.DWORD),('ids',ctypes.c_size_t*16)]
                    m=Members()
                    query=self.kernel.QueryInformationJobObject
                    query.argtypes=[w.HANDLE,ctypes.c_int,ctypes.c_void_p,w.DWORD,ctypes.c_void_p]
                    if not query(self.handle,3,ctypes.byref(m),ctypes.sizeof(m),None):raise AssertionError('job_inventory')
                    positive.append(m.count)
                    for pid in m.ids[:m.count]:
                        handle=kernel.OpenProcess(0x100000,False,pid)
                        if not handle:raise AssertionError('process_handle')
                        handles.append(handle)
                    if mode=='observer_error':raise AssertionError('synthetic_observer_error')
            finally:
                super().close()
                base_closed.append(self.handle is None)
    def wait_and_release(inject=False):
        try:
            # Check all handles before asserting, then release all even on failure.
            stopped=[kernel.WaitForSingleObject(handle,2000)==0 for handle in handles]
            assert all(stopped),'surviving_process'
            if inject:raise AssertionError('synthetic_wait_error')
        finally:
            for handle in handles:released.append(bool(kernel.CloseHandle(handle)))
            handles.clear()
    h.WindowsJob=ObservedJob
    try:
        for mode in MODES+('observer_error','wait_error'):
            positive.clear();released.clear();base_closed.clear()
            actual_mode='stall' if mode in ('observer_error','wait_error') else mode
            stalled=actual_mode in STALL_MODES
            with tempfile.TemporaryDirectory(prefix='egca-offline-supervision-') as tmp:
                root=Path(tmp)
                result=None;observer_failed=False;wait_failed=False
                try:
                    result=h.bounded_process([sys.executable,SELF,'controller',actual_mode],root,{k:os.environ[k] for k in ('SystemRoot','WINDIR') if k in os.environ},5,root/'capture')
                except AssertionError as exc:
                    if mode!='observer_error' or str(exc)!='synthetic_observer_error':raise
                    observer_failed=True
                finally:
                    try:wait_and_release(mode=='wait_error')
                    except AssertionError as exc:
                        if mode!='wait_error' or str(exc)!='synthetic_wait_error':raise
                        wait_failed=True
                assert observer_failed==(mode=='observer_error')
                assert wait_failed==(mode=='wait_error')
                assert all(base_closed) and all(released) and not handles
                verify_receipt(root,actual_mode,stalled)
                if result is not None:assert result['timeout']==stalled
                if stalled:
                    if actual_mode=='stall':assert (root/'stalled-child-ready').read_text()=='ready'
                    if result is not None:
                        # The timeout flag is decisive even if Windows reports exit code zero.
                        assert result['elapsed_seconds']<15,'watchdog_not_bounded'
                    assert not (root/'capture'/'stdout.raw').read_bytes(),'unexpected_final_worker_receipt'
                    assert max(positive)>=3,'controller_child_and_relay_not_observed'
                    verify_relay_closed(root)
                else:
                    assert result['exit_code']==0
                assert not (root/'client-stderr').read_bytes()
                records=(root/'journal').read_text()
                assert all(x not in records for x in ('fake-thread','fake-turn','synthetic','input'))
                print(json.dumps({'mode':mode,'no_second_submission':True,'turn_submitted':mode!='journal_intent','watchdog_timeout':result['timeout'] if result else None,
                    'observed_process_handles_signaled':True,'stalled_tree_observed':stalled,'relay_positive_then_refused':stalled,
                    'direct_child_exit_observed':actual_mode in ('stdout_held','trailing_frame'),
                    'post_terminal_final_receipt_absent':actual_mode in ('stdout_held','trailing_frame'),
                    'observer_failure_injected':observer_failed,'wait_failure_injected':wait_failed,
                    'base_close_completed':all(base_closed),'synchronization_handles_released':all(released),
                    'provider_invoked':False,'runnable':False}),flush=True)
    finally:
        try:
            if handles:wait_and_release()
        finally:h.WindowsJob=original

def inert_relay():
    import socket
    with socket.socket(socket.AF_INET if os.name=='nt' else socket.AF_UNIX) as listener:
        listener.bind(('127.0.0.1',0) if os.name=='nt' else 'offline-relay.sock')
        listener.listen()
        if os.name=='nt':Path('relay-port').write_text(str(listener.getsockname()[1]))
        while True:
            connection,_=listener.accept()
            with connection:connection.sendall(b'OFFLINE_RELAY')

def start_relay():
    import socket
    # Local Unix socket or Windows loopback only; never forwards requests.
    subprocess.Popen([sys.executable,SELF,'inert-relay'],start_new_session=os.name!='nt')
    deadline=time.monotonic()+2
    marker=Path('relay-port' if os.name=='nt' else 'offline-relay.sock')
    while not marker.exists():
        if time.monotonic()>deadline:raise AssertionError('relay_start')
        time.sleep(.01)
    with socket.socket(socket.AF_INET if os.name=='nt' else socket.AF_UNIX) as connection:
        connection.settimeout(1)
        connection.connect(('127.0.0.1',int(marker.read_text())) if os.name=='nt' else 'offline-relay.sock')
        assert connection.recv(32)==b'OFFLINE_RELAY'
    Path('relay-positive').write_text('reachable')


def verify_relay_closed(root):
    import socket
    assert (root/'relay-positive').read_text()=='reachable'
    with socket.socket(socket.AF_INET if os.name=='nt' else socket.AF_UNIX) as connection:
        connection.settimeout(3 if os.name=='nt' else .3)
        address=('127.0.0.1',int((root/'relay-port').read_text())) if os.name=='nt' else str(root/'offline-relay.sock')
        try:connection.connect(address)
        except (ConnectionRefusedError,FileNotFoundError):pass
        else:raise AssertionError('relay_survived')


def linux_controller(mode):
    import socket
    assert socket.if_nameindex()==[(1,'lo')],'network_namespace'
    start_relay()
    controller(mode)
    # Relay deliberately remains alive; PID namespace teardown owns cleanup.


def verify_linux_supervisor_stderr(result, stderr):
    if not result['timeout']:
        assert not stderr,'unexpected_supervisor_stderr'
        return
    assert result['cleanup']=='linux_pid_namespace_reaped','namespace_reap_unverified'
    assert result['exit_code']!=0,'timeout_monitor_exit_unexpected'
    # On the qualified WSL guest, unshare reaps the SIGKILLed init but fails
    # to propagate that signal to itself. This exact monitor diagnostic is
    # permitted only after the watchdog verified reap, never for a success.
    assert not stderr or (result['exit_code']==1 and stderr==b'unshare: sigprocmask unblock failed: Invalid argument\n'),'unexpected_supervisor_stderr'


def check_linux():
    import socket
    if sys.platform!='linux' or socket.if_nameindex()!=[(1,'lo')]:
        raise h.Refusal('requires_outer_offline_network_namespace')
    for mode in MODES:
        with tempfile.TemporaryDirectory(prefix='egca-linux-lifecycle-') as tmp:
            root=Path(tmp)
            argv=['/usr/bin/unshare','--net','--pid','--fork','--mount-proc',sys.executable,SELF,'linux-controller',mode]
            result=h.bounded_process(argv,root,{'PATH':'/usr/bin:/bin','PYTHONDONTWRITEBYTECODE':'1'},2 if mode=='stall' else 5,root/'capture')
            assert (root/'relay-positive').read_text()=='reachable'
            stalled=mode in STALL_MODES
            verify_receipt(root,mode,stalled)
            assert result['timeout']==stalled
            if stalled:
                if mode=='stall':assert (root/'stalled-child-ready').read_text()=='ready'
                assert result['elapsed_seconds']<15,'watchdog_not_bounded'
                assert not (root/'capture'/'stdout.raw').read_bytes(),'unexpected_final_worker_receipt'
            else:assert result['exit_code']==0
            assert not (root/'client-stderr').read_bytes()
            verify_linux_supervisor_stderr(result,(root/'capture'/'stderr.raw').read_bytes())
            verify_relay_closed(root)
            # Exact staged script path is unique to this rehearsal; inspect only
            # exit status, never publish process inventory or identifiers.
            import re
            survivor=subprocess.run(['/usr/bin/pgrep','-f',re.escape(SELF)+r' (linux-controller|server|inert-relay|stdout-holder)'],capture_output=True)
            assert survivor.returncode==1,'fake_process_survived_or_inventory_failed'
            print(json.dumps({'mode':mode,'no_second_submission':True,'turn_submitted':mode!='journal_intent','watchdog_timeout':result['timeout'],
                'relay_positive_then_refused':True,'fake_processes_absent':True,
                'direct_child_exit_observed':mode in ('stdout_held','trailing_frame'),
                'post_terminal_final_receipt_absent':mode in ('stdout_held','trailing_frame'),
                'provider_route_used':False,'runnable':False}),flush=True)

if __name__=='__main__':
    if sys.argv[1:]==['check']:check()
    elif sys.argv[1:]==['check-linux']:check_linux()
    elif sys.argv[1:]==['inert-relay']:inert_relay()
    elif sys.argv[1:]==['stdout-holder']:stdout_holder()
    elif len(sys.argv)==3 and sys.argv[2] in MODES and sys.argv[1] in ('controller','server','linux-controller'):
        globals()[sys.argv[1].replace('-','_')](sys.argv[2])
    else:raise SystemExit('fixed offline actions only')
