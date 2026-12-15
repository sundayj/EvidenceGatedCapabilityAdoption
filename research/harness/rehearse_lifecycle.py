"""Offline fixed fake client through the launcher's existing Windows supervisor."""
import ctypes,json,os,subprocess,sys,tempfile,time
from pathlib import Path
import runner as h
from phase_journal import PhaseJournal
from lifecycle_recorder import PendingRecorder
from rehearse_supervision import send_frame,response
from test_lifecycle_recorder import event,ack
SELF=str(Path(__file__).resolve())
MODES=('response_first','event_first','missing','after_ack','failed','malformed','foreign','rejected','stall')

def server(mode):
    for line in sys.stdin:
        frame=json.loads(line)
        method=frame['method']
        with open('submission-count','a') as f:f.write('thread\n' if method=='thread/start' else 'turn\n')
        if method=='thread/start':
            print(json.dumps({'id':1,'result':{'thread':{'id':'fake-thread'}}}),flush=True)
            continue
        assert method=='turn/start'
        if mode=='stall':
            Path('stalled-child-ready').write_text('ready')
            time.sleep(30)
        if mode=='missing':print(event('turn/started'),flush=True);return
        if mode=='malformed':print('{bad',flush=True);return
        if mode=='foreign':print(event('turn/started',thread='foreign'),flush=True);return
        if mode=='rejected':
            print(json.dumps({'id':2,'error':{'code':-1,'message':'synthetic'}}),flush=True);return
        frames=[event('turn/started'),ack()] if mode=='event_first' else [ack(),event('turn/started')]
        if mode=='after_ack':frames=[ack()]
        else:frames.append(event('turn/completed','failed' if mode=='failed' else 'completed'))
        for value in frames:print(value,flush=True)
        return

def controller(mode):
    with (Path.cwd()/'client-stderr').open('wb') as err:
        p=subprocess.Popen([sys.executable,SELF,'server',mode],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err,text=True,close_fds=True)
        j=PhaseJournal.create(Path.cwd()/'journal')
        try:
            send_frame(p,{'id':1,'method':'thread/start','params':{}})
            thread=response(p.stdout,1,[])['thread']['id']
            r=PendingRecorder(thread,2,j)
            j.append('turn_write_intent')
            send_frame(p,{'id':2,'method':'turn/start','params':{'threadId':thread,'input':[]}})
            j.append('turn_flushed')
            try:
                for line in p.stdout:r.feed(line)
            except Exception:pass  # Recorder seals refusal; no values are logged.
            print(json.dumps(r.finish()),flush=True)
        finally:
            j.close()
            # The real outer supervisor owns descendant cleanup, including stall.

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
            stalled=mode in ('stall','observer_error','wait_error')
            with tempfile.TemporaryDirectory(prefix='egca-offline-supervision-') as tmp:
                root=Path(tmp)
                result=None;observer_failed=False;wait_failed=False
                try:
                    result=h.bounded_process([sys.executable,SELF,'controller','stall' if stalled else mode],root,{k:os.environ[k] for k in ('SystemRoot','WINDIR') if k in os.environ},2 if stalled else 5,root/'capture')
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
                assert (root/'submission-count').read_text().splitlines()==['thread','turn']
                if result is not None:assert result['timeout']==stalled
                if stalled:
                    assert (root/'stalled-child-ready').read_text()=='ready'
                    assert max(positive)>=2,'controller_and_child_not_observed'
                else:
                    assert result['exit_code']==0
                    receipt=json.loads((root/'capture'/'stdout.raw').read_text())
                    assert receipt['request_bound']==(mode in ('response_first','event_first','after_ack','failed'))
                    assert receipt['recorder_refused']==(mode in ('malformed','foreign'))
                    assert receipt['explicit_rpc_rejection']==(mode=='rejected')
                    assert receipt['terminal_outcome']==('failed' if mode=='failed' else 'completed' if mode in ('response_first','event_first') else None)
                    assert receipt['provider_admission_known'] is False and receipt['runnable'] is False
                assert not (root/'client-stderr').read_bytes()
                records=(root/'journal').read_text()
                assert all(x not in records for x in ('fake-thread','fake-turn','synthetic','input'))
                print(json.dumps({'mode':mode,'one_submission':True,'watchdog_timeout':result['timeout'] if result else None,
                    'observed_process_handles_signaled':True,'stalled_tree_observed':stalled,
                    'observer_failure_injected':observer_failed,'wait_failure_injected':wait_failed,
                    'base_close_completed':all(base_closed),'synchronization_handles_released':all(released),
                    'provider_invoked':False,'runnable':False}),flush=True)
    finally:
        try:
            if handles:wait_and_release()
        finally:h.WindowsJob=original

def inert_relay():
    import socket
    with socket.socket(socket.AF_UNIX) as listener:
        listener.bind('offline-relay.sock');listener.listen()
        while True:
            connection,_=listener.accept()
            with connection:connection.sendall(b'OFFLINE_RELAY')

def linux_controller(mode):
    import socket
    assert socket.if_nameindex()==[(1,'lo')],'network_namespace'
    # A local fixed marker service, not a provider proxy or auth route.
    subprocess.Popen([sys.executable,SELF,'inert-relay'],start_new_session=True)
    deadline=time.monotonic()+2
    while not Path('offline-relay.sock').exists():
        if time.monotonic()>deadline:raise AssertionError('relay_start')
        time.sleep(.01)
    with socket.socket(socket.AF_UNIX) as connection:
        connection.settimeout(1);connection.connect('offline-relay.sock')
        assert connection.recv(32)==b'OFFLINE_RELAY'
    Path('relay-positive').write_text('reachable')
    controller(mode)
    # Relay deliberately remains alive; PID namespace teardown owns cleanup.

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
            assert (root/'submission-count').read_text().splitlines()==['thread','turn']
            assert result['timeout']==(mode=='stall')
            if mode=='stall':assert (root/'stalled-child-ready').read_text()=='ready'
            else:
                assert result['exit_code']==0
                receipt=json.loads((root/'capture'/'stdout.raw').read_text())
                assert receipt['request_bound']==(mode in ('response_first','event_first','after_ack','failed'))
                assert receipt['candidate_observed_on_thread']==(mode=='missing')
                assert receipt['recorder_refused']==(mode in ('malformed','foreign'))
                assert receipt['explicit_rpc_rejection']==(mode=='rejected')
                assert receipt['terminal_outcome']==('failed' if mode=='failed' else 'completed' if mode in ('response_first','event_first') else None)
                assert not receipt['provider_admission_known'] and not receipt['runnable']
            assert not (root/'client-stderr').read_bytes()
            assert not (root/'capture'/'stderr.raw').read_bytes()
            with socket.socket(socket.AF_UNIX) as connection:
                connection.settimeout(.3)
                try:connection.connect(str(root/'offline-relay.sock'))
                except (ConnectionRefusedError,FileNotFoundError):pass
                else:raise AssertionError('relay_survived')
            # Exact staged script path is unique to this rehearsal; inspect only
            # exit status, never publish process inventory or identifiers.
            import re
            survivor=subprocess.run(['/usr/bin/pgrep','-f',re.escape(SELF)+r' (linux-controller|server|inert-relay)'],capture_output=True)
            assert survivor.returncode==1,'fake_process_survived_or_inventory_failed'
            print(json.dumps({'mode':mode,'one_submission':True,'watchdog_timeout':result['timeout'],
                'relay_positive_then_refused':True,'fake_processes_absent':True,
                'provider_route_used':False,'runnable':False}),flush=True)

if __name__=='__main__':
    if sys.argv[1:]==['check']:check()
    elif sys.argv[1:]==['check-linux']:check_linux()
    elif sys.argv[1:]==['inert-relay']:inert_relay()
    elif len(sys.argv)==3 and sys.argv[2] in MODES and sys.argv[1] in ('controller','server','linux-controller'):
        globals()[sys.argv[1].replace('-','_')](sys.argv[2])
    else:raise SystemExit('fixed offline actions only')
