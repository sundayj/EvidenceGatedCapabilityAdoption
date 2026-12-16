import copy
import concurrent.futures
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
import runner as h
import toy_controller as t


def example():
    pre={'observed_at':100,'binding':'a'*64,'owner_match':True,'chatgpt_only':True,
         'credits':0,'reload_off':True,'ordinary_usage_allowed':True,
         'windows':{'primary':{'used_percent':5,'resets_at':1000}},'evidence_sha256':'b'*64}
    events=[{'type':'tool_start','id':'one','command':'printf TELEMETRY_OK'},
            {'type':'tool_end','id':'one','exit_code':0,'stdout':'TELEMETRY_OK','stderr':''},
            {'type':'final','text':'DONE'},
            {'type':'usage','input':10,'output':2,'cached':3,'reasoning':None}]
    post=copy.deepcopy(pre);post['observed_at']=105
    return {'kind':'synthetic','now':100,'end':105,'binding':'a'*64,'pre':pre,'post':post,
            'events':events,'receipt':{'events_sha256':h.digest(h.canonical(events)),
            'unique_tools':1,'stdout':'TELEMETRY_OK'},'ambiguous':False}


class ToyTests(unittest.TestCase):
    def test_namespace_init_identity_and_reap(self):
        # Pure metadata/handle mocks; the Linux pipe rehearsal exercises the
        # real PID namespace, signal delivery, relay and watchdog together.
        import select
        for identity,ready in ((True,True),(False,True),(True,False)):
            with self.subTest(identity=identity,ready=ready):
                proc=Mock(pid=42); proc.poll.return_value=None
                children=Mock(); children.read_text.return_value='43'
                status=Mock(); status.read_text.return_value='PPid:\t42\nNSpid:\t43\t'+('1' if identity else '2')+'\n'
                poller=Mock(); poller.poll.return_value=[(7,1)] if ready else []
                with patch.object(h,'Path',side_effect=(children,status)), \
                     patch.object(h.os,'pidfd_open',return_value=7,create=True), \
                     patch.object(h.os,'close') as close, \
                     patch.object(h.signal,'SIGKILL',9,create=True), \
                     patch.object(h.signal,'pidfd_send_signal',create=True) as send, \
                     patch.object(select,'POLLIN',1,create=True), \
                     patch.object(select,'poll',return_value=poller,create=True):
                    if identity and ready:
                        self.assertIs(h.kill_pid_namespace_init(proc),True)
                        proc.wait.assert_called_once()
                    else:
                        with self.assertRaises(h.Refusal):h.kill_pid_namespace_init(proc)
                        proc.wait.assert_not_called()
                    if identity:send.assert_called_once_with(7,h.signal.SIGKILL)
                    else:send.assert_not_called()
                    close.assert_called_once_with(7)

    def test_linux_monitor_stderr_is_timeout_and_reap_bound(self):
        from rehearse_lifecycle import verify_linux_supervisor_stderr
        expected=b'unshare: sigprocmask unblock failed: Invalid argument\n'
        timeout={'timeout':True,'cleanup':'linux_pid_namespace_reaped','exit_code':1}
        verify_linux_supervisor_stderr(timeout,expected)
        verify_linux_supervisor_stderr(dict(timeout,exit_code=-9),b'')
        verify_linux_supervisor_stderr({'timeout':False},b'')
        for result,stderr in ((dict(timeout,timeout=False),expected),
                              (dict(timeout,cleanup='posix_process_group'),expected),
                              (dict(timeout,exit_code=0),expected),
                              (dict(timeout,exit_code=2),expected),
                              (timeout,expected+b'extra\n'),(timeout,b'other\n')):
            with self.assertRaises(AssertionError):verify_linux_supervisor_stderr(result,stderr)

    def test_fresh_negative_predicates(self):
        for key,value in [('observed_at',69),('observed_at',101),('observed_at',float('nan')),
                          ('credits',True),('credits',1),('credits',None),('reload_off',None),
                          ('owner_match',False),('ordinary_usage_allowed',None),('binding','c'*64)]:
            r=example()['pre'];r[key]=value
            with self.subTest(key=key,value=value), self.assertRaises(h.Refusal):t.fresh(r,100,'a'*64)
        for key,value in [('used_percent',11),('used_percent',True),('resets_at',160),('resets_at',None)]:
            r=example()['pre'];r['windows']['primary'][key]=value
            with self.assertRaises(h.Refusal):t.fresh(r,100,'a'*64)

    def test_reservation_race_and_restart(self):
        with tempfile.TemporaryDirectory() as tmp:
            def attempt(_):
                try:t.reserve(tmp,'a'*64);return True
                except h.Refusal:return False
            with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
                self.assertEqual(sum(pool.map(attempt,range(16))),1)
            marker=Path(tmp)/'attempt.reserved.json';before=marker.read_bytes()
            with self.assertRaises(h.Refusal):t.reserve(tmp,'b'*64)
            self.assertEqual(marker.read_bytes(),before)
            marker.write_bytes(b'partial')
            with self.assertRaises(h.Refusal):t.reserve(tmp,'a'*64)

    def test_cli_success_and_ambiguous_never_repeated(self):
        for ambiguous in (False,True):
            with tempfile.TemporaryDirectory() as tmp:
                path=Path(tmp)/'input.json';r=example();r['ambiguous']=ambiguous;path.write_bytes(h.canonical(r))
                cmd=[sys.executable,str(h.ROOT/'toy_controller.py'),'simulate',str(path),'--state-dir',tmp]
                first=subprocess.run(cmd,capture_output=True,text=True,timeout=5)
                self.assertEqual(first.returncode,2 if ambiguous else 0,first.stdout+first.stderr)
                self.assertFalse(json.loads(first.stdout)['runnable'])
                second=subprocess.run(cmd,capture_output=True,text=True,timeout=5)
                self.assertEqual(second.returncode,2)
                self.assertIn('attempt_already_reserved',second.stdout)

    def test_event_receipt_and_deadline_refusals_consume_reservation(self):
        variants=[]
        for key,value in [('end',160),('ambiguous',None)]:
            r=example();r[key]=value;variants.append(r)
        for index,key,value in [(0,'command','printf OTHER'),(1,'stdout','WRONG'),
                                 (1,'exit_code',False),(3,'cached',11),(3,'output',None)]:
            r=example();r['events'][index][key]=value;variants.append(r)
        r=example();r['events'].append(r['events'][0]);variants.append(r)
        r=example();r['events'].pop();variants.append(r)
        r=example();r['receipt']['unique_tools']=True;variants.append(r)
        r=example();r['post']['reload_off']=None;variants.append(r)
        for r in variants:
            with tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(h.Refusal):t.simulate(r,tmp)
                with self.assertRaises(h.Refusal):t.simulate(example(),tmp)

    def test_sixty_second_cap_uses_existing_cleanup(self):
        self.assertEqual(t.CAP_SECONDS,60)
        # Short physical canary tests the same helper's tree cleanup, not a model.
        with tempfile.TemporaryDirectory(dir=h.ROOT.parents[1]/'.harness-local') as tmp:
            root=Path(tmp)
            result=h.bounded_process([sys.executable,str(h.ROOT/'fake_cli.py'),'timeout'],
                root,h.clean_env(root),0.6,root/'raw')
            self.assertTrue(result['timeout'])
            import time
            time.sleep(2.2)
            self.assertFalse((root/'escaped-child.txt').exists())


if __name__=='__main__':unittest.main()
