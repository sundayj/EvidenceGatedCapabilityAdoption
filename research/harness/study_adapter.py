"""Synthetic study qualification only. No launcher, native client or authorization.

The existing exchange owns exit/EOF/cleanup; this protocol owns bounded
frames, identity and study telemetry. Unknown native shapes remain blockers.
"""
import json
import time
from pathlib import PurePosixPath

from lifecycle_recorder import PendingRecorder
from phase_journal import mark
from preflight import qualify, finite, load_record
from rehearse_supervision import INITIALIZE, INITIALIZED, decode_frame
from runner import Refusal, canonical, digest

FRAME_LIMIT = 1024 * 1024
BYTE_LIMIT = 32 * FRAME_LIMIT
FRAME_COUNT = 10000
USAGE = {'inputTokens','outputTokens','cachedInputTokens','reasoningOutputTokens','totalTokens'}
FAKE_VERSION = 'fake-codex/0.154.0'


def require(condition, reason):
    if not condition: raise Refusal(reason)


class Wire:
    def __init__(self, proc, deadline, clock=time.monotonic):
        self.proc, self.deadline, self.clock = proc, deadline, clock
        self.size = self.count = 0

    def check(self):
        require(self.clock() < self.deadline, 'study_deadline')

    def send(self, value):
        self.check()
        line = (json.dumps(value) + '\n').encode('utf-8')
        require(self.proc.stdin.write(line) == len(line), 'short_write')
        self.proc.stdin.flush()
        self.check()

    def read(self):
        self.check()
        line = self.proc.stdout.readline(FRAME_LIMIT+1)
        self.check()
        self.size += len(line)
        self.count += 1
        require(bool(line) and line.endswith(b'\n') and len(line) <= FRAME_LIMIT
                and self.size <= BYTE_LIMIT and self.count <= FRAME_COUNT, 'frame_budget_or_eof')
        return decode_frame(line.decode('utf-8',errors='strict'))

    def response(self, identity):
        # No unbounded startup notification buffering or substring version check.
        value = self.read()
        require(set(value)=={'id','result'} and type(value['id']) is int and
                value['id']==identity and isinstance(value['result'],dict), 'startup_response')
        return value['result']


def usage(value):
    require(isinstance(value,dict) and USAGE <= set(value) <= USAGE | {'cacheWriteInputTokens'} and
            all(type(v) is int and v >= 0 for v in value.values()), 'usage_fields')
    require(value['cachedInputTokens'] <= value['inputTokens'] and
            value['reasoningOutputTokens'] <= value['outputTokens'] and
            value['totalTokens']==value['inputTokens']+value['outputTokens'], 'usage_arithmetic')
    return value


def workspace(path):
    require(isinstance(path,str) and not any(c in path for c in ('\\','\x00')), 'workspace_path')
    p=PurePosixPath(path)
    require(p.is_absolute() and p.parts[:2]==('/','work') and '..' not in p.parts, 'workspace_path')


class Items:
    def __init__(self):
        self.active, self.done, self.deltas = {}, {}, {}
        self.total = None
        self.updates = self.tools = self.failures = self.messages = 0

    def event(self, method, p):
        if method=='thread/tokenUsage/updated':
            require(set(p)=={'threadId','turnId','tokenUsage'}, 'usage_envelope')
            u=p['tokenUsage']
            require(isinstance(u,dict) and set(u)=={'last','total'}, 'usage_shape')
            last,total=usage(u['last']),usage(u['total'])
            require(set(last)==set(total) and all(last[k]<=total[k] for k in total), 'usage_last')
            if self.total is not None:
                require(set(total)==set(self.total) and all(total[k]>=self.total[k] for k in total), 'usage_regression')
            self.total=total;self.updates+=1
            return
        if method in ('item/commandExecution/outputDelta','item/agentMessage/delta'):
            require(set(p)=={'threadId','turnId','itemId','delta'} and isinstance(p['delta'],str), 'delta_shape')
            i=PendingRecorder._id(p['itemId'])
            expected='commandExecution' if method.startswith('item/commandExecution') else 'agentMessage'
            require(i in self.active and self.active[i]['type']==expected, 'delta_identity')
            self.deltas.setdefault(i,[]).append(p['delta'])
            return
        require(method in ('item/started','item/completed') and set(p)=={'threadId','turnId','item'}, 'item_envelope')
        item=p['item'];require(isinstance(item,dict), 'item_shape')
        i=PendingRecorder._id(item.get('id'));kind=item.get('type');starting=method=='item/started'
        require(i not in self.done, 'duplicate_item')
        if kind=='commandExecution':
            required={'type','id','command','cwd','commandActions','status'}
            require(required<=set(item)<=required|{'exitCode','aggregatedOutput','durationMs','source','pluginId','processId','scriptPath'}
                    and isinstance(item['command'],str) and isinstance(item['commandActions'],list)
                    and item.get('source','agent')=='agent' and item.get('pluginId') is None
                    and item.get('scriptPath') is None, 'command_shape')
            workspace(item['cwd'])
        elif kind=='fileChange':
            require(set(item)=={'id','type','changes','status'} and isinstance(item['changes'],list) and item['changes'], 'edit_shape')
            for change in item['changes']:
                require(isinstance(change,dict) and set(change)=={'path','kind','diff'} and isinstance(change['diff'],str)
                        and isinstance(change['kind'],dict), 'edit_change_shape')
                k=change['kind']
                require(k in ({'type':'add'},{'type':'delete'},{'type':'update'},{'type':'update','movePath':None}), 'edit_kind')
                workspace(change['path'])
        elif kind=='agentMessage':
            require(set(item)=={'id','type','text'} and isinstance(item['text'],str), 'message_shape')
        else:raise Refusal('unsupported_item')
        if starting:
            require(i not in self.active and (kind=='agentMessage' or item['status']=='inProgress'), 'item_start')
            self.active[i]=item;return
        before=self.active.pop(i,None)
        if kind=='commandExecution':
            require(before is not None and all(before[k]==item[k] for k in ('type','command','cwd','commandActions'))
                    and item['status'] in ('completed','failed','declined') and
                    (type(item.get('exitCode')) is int or (item['status']!='completed' and item.get('exitCode') is None))
                    and isinstance(item.get('aggregatedOutput'),str), 'command_completion')
            self.tools+=1;self.failures+=item['status']!='completed' or item.get('exitCode')!=0
        elif kind=='fileChange':
            require((before is None or before['type']==kind) and item['status'] in ('completed','failed','declined'), 'edit_completion')
            self.tools+=1;self.failures+=item['status']!='completed'
        else:
            require(before is None or before['type']==kind, 'message_completion');self.messages+=1
        if i in self.deltas:
            require(''.join(self.deltas.pop(i))==item.get('aggregatedOutput' if kind=='commandExecution' else 'text'), 'delta_completion')
        self.done[i]=digest(canonical(item))

    def finish(self, turn):
        require(not self.active and not self.deltas and self.total is not None and self.messages and self.tools,
                'incomplete_study_telemetry')
        inventory=turn['items'];require(isinstance(inventory,list), 'terminal_inventory')
        seen={}
        for item in inventory:
            require(isinstance(item,dict), 'terminal_item');i=PendingRecorder._id(item.get('id'))
            require(i not in seen, 'duplicate_terminal_item');seen[i]=digest(canonical(item))
        require(seen==self.done, 'terminal_inventory_mismatch')
        return {'usage':self.total,'usage_updates':self.updates,'tools':self.tools,'tool_failures':self.failures,
                'messages':self.messages,'provider_admission_known':False,'runnable':False}


def fake_protocol(proc, record, exact, clock, journal):
    """Only the fixed fake version and synthetic request, never a native route."""
    history=record=={'kind':'study_history_fake','deadline':exact}
    require((history or record=={'kind':'study_fake','deadline':exact}) and journal is not None and finite(exact)
            and 0<exact-clock()<=600, 'synthetic_only')
    if history:
        from study_history import fresh_thread, history_request, reconcile_history
    wire=Wire(proc,exact,clock);wire.send(INITIALIZE)
    require(wire.response(0)=={'userAgent':FAKE_VERSION}, 'fake_version')
    wire.send(INITIALIZED)
    mark(journal,'thread_write_intent')
    wire.send({'id':1,'method':'thread/start','params':{'model':'synthetic-model','ephemeral':not history,'cwd':'/work','approvalPolicy':'never'}})
    mark(journal,'thread_flushed')
    response=wire.response(1)
    require(set(response)=={'thread'} and isinstance(response['thread'],dict), 'thread_response')
    snapshot=response['thread']
    require(set(snapshot)==({'id','ephemeral','historyMode','turns'} if history else {'id'}), 'thread_response')
    thread=fresh_thread(snapshot) if history else PendingRecorder._id(snapshot['id']);mark(journal,'thread_acknowledged')
    recorder=PendingRecorder(thread,2,journal);items=Items()
    mark(journal,'turn_write_intent')
    wire.send({'id':2,'method':'turn/start','params':{'threadId':thread,'input':[{'type':'text','text':'Synthetic coding fixture.'}]}})
    mark(journal,'turn_flushed')
    while True:
        frame=wire.read();method=frame.get('method')
        if 'id' in frame or method in ('turn/started','turn/completed'):
            terminal=method=='turn/completed'
            if terminal:
                require(recorder.bound is not None, 'terminal_before_reply')
                p=frame.get('params');require(isinstance(p,dict) and set(p)=={'threadId','turn'}, 'terminal_envelope')
                turn=p['turn'];require(isinstance(turn,dict) and {'id','status','error','items'}<=set(turn) and
                                         (history or set(turn)=={'id','status','error','items'}), 'terminal_shape')
                # Correlate only allowlisted metadata; full item inventory checked separately.
                projected=dict(frame,params=dict(p,turn=dict(turn,items=[])))
                recorder.feed(json.dumps(projected))
                require(recorder.finish()['terminal_outcome']=='completed' and turn['error'] is None, 'terminal_failure')
                if history:
                    mark(journal,'history_write_intent');wire.send(history_request(thread));mark(journal,'history_flushed')
                    receipt=reconcile_history(snapshot,recorder,items,frame,wire.response(3))
                    mark(journal,'history_reconciled')
                else:receipt=items.finish(turn)
                mark(journal,'telemetry_validated');wire.check();return receipt
            if 'id' in frame and 'result' in frame:
                result=frame['result'];require(isinstance(result,dict) and set(result)=={'turn'}, 'turn_response')
                turn=result['turn']
            elif method=='turn/started':
                p=frame.get('params');require(isinstance(p,dict) and set(p)=={'threadId','turn'}, 'turn_start_envelope')
                turn=p['turn']
            else:
                recorder.feed(json.dumps(frame));raise Refusal('rpc_rejected')
            require(isinstance(turn,dict) and set(turn)=={'id','items','status'} and turn['items']==[] and
                    turn['status']=='inProgress', 'turn_start_shape')
            recorder.feed(json.dumps(frame));require(not recorder.rejected, 'rpc_rejected');continue
        require(set(frame)=={'method','params'} and recorder.bound is not None and recorder.bound.started, 'unbound_item')
        p=frame['params'];require(isinstance(p,dict) and p.get('threadId')==thread and p.get('turnId')==recorder.bound.turn, 'event_identity')
        items.event(method,p)


def observation(record, block_end):
    require(qualify(record)['synthetic_policy_pass'] and record['policy'].get('billing_policy')=='zero_credit_observation_v1'
            and record['policy']['max_age_seconds']<=30 and finite(block_end) and record['now']<=block_end,
            'study_observation')
    windows=record['facts']['quota']['windows']
    require(all(w['reset_at']>block_end for w in windows.values()), 'reset_inside_block')
    return {k:(w['metric'],w['reset_at']) for k,w in windows.items()}


def finalize_synthetic(pre, post, block_end, finished_at, deadline, now, result, records, stdout, stderr, *, teardown_verified, history=False):
    """Controller gate: a worker's intermediate success is never final success."""
    require(observation(pre,block_end)==observation(post,block_end) and pre['policy']==post['policy'] and
            pre['manifest']==post['manifest'] and pre['now']<=finished_at<=post['now'] and
            all(f['observed_at']>=finished_at for f in post['facts'].values()), 'post_binding')
    require(finite(now) and now<deadline and result['timeout'] is False and result['exit_code']==0 and
            teardown_verified is True and not stderr and len(stdout)<=4096, 'controller_outcome')
    phases=[r['phase'] for r in records]
    expected=['controller_started','worker_entered','native_started','thread_write_intent','thread_flushed','thread_acknowledged',
              'turn_write_intent','turn_flushed','turn_acknowledged','turn_started_observed','terminal_completed','telemetry_validated',
              'client_cleanup_started','client_cleanup_complete','cleanup_started','cleanup_complete']
    require(type(history) is bool,'history_mode')
    if history:expected[expected.index('telemetry_validated'):expected.index('telemetry_validated')]=['history_write_intent','history_flushed','history_reconciled']
    alternate=expected.copy();alternate.insert(8,'turn_candidate_observed')
    require(phases in (expected,alternate), 'journal_success_inventory')
    value=load_record(stdout);require(isinstance(value,dict) and set(value)=={'usage','usage_updates','tools','tool_failures','messages','provider_admission_known','runnable'}, 'receipt_shape')
    usage(value['usage'])
    require(value['runnable'] is False and value['provider_admission_known'] is False and
            all(type(value[k]) is int and value[k]>0 for k in ('usage_updates','tools','messages')) and
            type(value['tool_failures']) is int and 0<=value['tool_failures']<=value['tools'], 'receipt_counts')
    return dict(value,synthetic_qualified=True)
