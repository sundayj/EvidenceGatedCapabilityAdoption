"""Offline-only targeted study resource and native-schema refusal controls."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import Mock, patch

import runner as h
import study_adapter as a
from test_study_adapter import events, require_linux_boundary

SELF=str(Path(__file__).resolve())
CAP=4096


def emit(mode):
    """Fixed inert writer; deliberately catches file-limit error and exits zero."""
    require_linux_boundary()
    import resource
    if resource.getrlimit(resource.RLIMIT_FSIZE)!=(CAP,CAP):
        raise h.Refusal('capture_limit_unverified')
    fd=2 if mode=='stderr' else 1
    try:
        os.write(fd,b'x'*(CAP+1 if mode!='under' else CAP-1))
        if mode!='under':os.write(fd,b'x')
    except OSError:
        if mode=='under':raise


def check_linux():
    require_linux_boundary()
    for mode in ('under','stdout','stderr'):
        with tempfile.TemporaryDirectory(prefix='study-limits-') as tmp:
            root=Path(tmp);output=root/'capture';deadline=time.monotonic()+5
            argv=['/usr/bin/unshare','--net','--pid','--fork','--mount-proc',sys.executable,SELF,'emit',mode]
            refused=False
            try:
                result=h.bounded_process(argv,root,{'PATH':'/usr/bin:/bin','PYTHONDONTWRITEBYTECODE':'1'},5,output,
                                         deadline=deadline,capture_limit=CAP)
                assert mode=='under' and result['exit_code']==0 and not result['timeout']
            except h.Refusal as exc:
                assert mode!='under' and str(exc)=='capture_limit_reached'
                refused=True
            sizes=[(output/name).stat().st_size for name in ('stdout.raw','stderr.raw')]
            assert sizes=={'under':[CAP-1,0],'stdout':[CAP,0],'stderr':[0,CAP]}[mode]
            p=subprocess.run(['/usr/bin/pgrep','-f',re.escape(SELF)+r' emit (under|stdout|stderr)( |$)'],
                             capture_output=True,timeout=5)
            assert p.returncode==1 and not p.stdout and not p.stderr
            print(json.dumps({'mode':mode,'capture_cap':CAP,'sizes':sizes,'refused':refused,
                              'fake_processes_absent':True,'runnable':False}),flush=True)


class LimitsTests(unittest.TestCase):
    def test_expired_deadline_refuses_before_output_or_launch(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(h.subprocess,'Popen') as launch:
            output=Path(tmp)/'capture'
            for deadline in (time.monotonic()-1,float('nan'),float('inf'),True,time.monotonic()+10):
                with self.assertRaises(h.Refusal):h.bounded_process([],tmp,{},5,output,deadline=deadline)
            launch.assert_not_called();self.assertFalse(output.exists())

    @unittest.skipUnless(os.name=='nt','Windows job timing mock')
    def test_wait_uses_remaining_deadline_and_late_zero_refuses(self):
        for late in (False,True):
            with tempfile.TemporaryDirectory() as tmp:
                tick=[10.0];proc=Mock(returncode=0);proc.poll.return_value=0;job=Mock()
                def launch(*args,**kwargs):tick[0]=12.0;return proc
                def wait(timeout):
                    if timeout!=5:tick[0]=15.0 if late else 13.0
                    return 0
                proc.wait.side_effect=wait
                with patch.object(h.time,'monotonic',side_effect=lambda:tick[0]), \
                        patch.object(h,'WindowsJob',return_value=job),patch.object(h.subprocess,'Popen',side_effect=launch):
                    if late:
                        with self.assertRaisesRegex(h.Refusal,'absolute_deadline_expired'):
                            h.bounded_process(['fake'],tmp,{},5,Path(tmp)/'capture',deadline=15)
                    else:
                        self.assertFalse(h.bounded_process(['fake'],tmp,{},5,Path(tmp)/'capture',deadline=15)['timeout'])
                self.assertEqual(proc.wait.call_args_list[0].kwargs,{'timeout':3.0});job.close.assert_called()

    @unittest.skipUnless(os.name=='nt','Linux-only hard file-size enforcement must refuse on Windows')
    def test_unsupported_capture_limit_refuses(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(h.subprocess,'Popen') as launch:
            with self.assertRaisesRegex(h.Refusal,'unsupported_capture_limit'):
                h.bounded_process([],tmp,{},5,Path(tmp)/'capture',capture_limit=CAP)
            launch.assert_not_called()

    def test_native_terminal_summary_cannot_substitute_full_inventory(self):
        # Pinned native terminal emission is Summary or NotLoaded; even a
        # correct final message summary does not prove complete item inventory.
        e=events('response_first');items=a.Items()
        for frame in e[:-1]:items.event(frame['method'],frame['params'])
        full=e[-1]['params']['turn'];self.assertEqual(items.finish(full)['tools'],3)
        for view,inventory in (('summary',[full['items'][-1]]),('notLoaded',[])):
            with self.assertRaisesRegex(h.Refusal,'terminal_inventory_mismatch'):
                items.finish(dict(full,itemsView=view,items=inventory))


if __name__=='__main__':
    if sys.argv[1:]==['check-linux']:check_linux()
    elif len(sys.argv)==3 and sys.argv[1]=='emit' and sys.argv[2] in ('under','stdout','stderr'):emit(sys.argv[2])
    else:unittest.main()
