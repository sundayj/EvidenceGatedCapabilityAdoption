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
    handles=[];positive=[]
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    kernel.OpenProcess.argtypes=[w.DWORD,w.BOOL,w.DWORD];kernel.OpenProcess.restype=w.HANDLE
    kernel.WaitForSingleObject.argtypes=[w.HANDLE,w.DWORD]
    kernel.CloseHandle.argtypes=[w.HANDLE]
    class ObservedJob(original):
        def close(self):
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
            super().close()
    h.WindowsJob=ObservedJob
    try:
        for mode in MODES:
            handles.clear();positive.clear()
            with tempfile.TemporaryDirectory(prefix='egca-offline-supervision-') as tmp:
                root=Path(tmp)
                result=h.bounded_process([sys.executable,SELF,'controller',mode],root,{k:os.environ[k] for k in ('SystemRoot','WINDIR') if k in os.environ},2 if mode=='stall' else 5,root/'capture')
                assert (root/'submission-count').read_text().splitlines()==['thread','turn']
                for handle in handles:
                    try:assert kernel.WaitForSingleObject(handle,2000)==0,'surviving_process'
                    finally:kernel.CloseHandle(handle)
                assert result['timeout']==(mode=='stall')
                if mode=='stall':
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
                print(json.dumps({'mode':mode,'one_submission':True,'watchdog_timeout':result['timeout'],
                    'observed_process_handles_signaled':True,'stalled_tree_observed':mode=='stall',
                    'provider_invoked':False,'runnable':False}),flush=True)
    finally:h.WindowsJob=original

if __name__=='__main__':
    if sys.argv[1:]==['check']:check()
    elif len(sys.argv)==3 and sys.argv[2] in MODES and sys.argv[1] in ('controller','server'):
        globals()[sys.argv[1]](sys.argv[2])
    else:raise SystemExit('fixed offline actions only')
