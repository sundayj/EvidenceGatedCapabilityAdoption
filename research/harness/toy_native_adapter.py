"""Review-only native request/event adapter. Only in-memory fake transport exists."""
import copy
from runner import Refusal, canonical, digest
from toy_controller import fresh, reserve, CAP_SECONDS

PROMPT = ('Use one shell tool invocation to print TELEMETRY_OK, then reply DONE. '
          'Do not read or write files, use network tools, or perform any other task.')
MODEL = 'gpt-6-astra'


class FakeTransport:
    def __init__(self, events, failure=None):
        self.events = copy.deepcopy(events)
        self.failure = failure
        self.sent = []
        self.tree_closed = self.relay_closed = False
        self.deadline = None

    def request(self, method, params):
        self.sent.append((method, copy.deepcopy(params)))
        if self.failure == method:
            raise Refusal('lost_response_no_replay')
        return {'thread': {'id': 'fake-thread'}} if method == 'thread/start' else {'turn': {'id':'fake-turn'}}

    def close(self):
        self.tree_closed = self.relay_closed = True


def requests(thread_id=None):
    if thread_id is None:
        return {'model':MODEL,'cwd':'/work','ephemeral':True,'approvalPolicy':'never',
                'approvalsReviewer':'user','permissions':'egca-guarded',
                'allowProviderModelFallback':False}
    return {'threadId':thread_id,'model':MODEL,'effort':'medium',
            'serviceTierForTurn':'default','approvalPolicy':'never',
            'approvalsReviewer':'user','input':[{'type':'text','text':PROMPT,'text_elements':[]}]}


def _validate_native(events, thread, turn):
    started = ended = final = usage = terminal = None
    for event in events:
        if not isinstance(event,dict) or set(event) != {'method','params'}:
            raise Refusal('native_event_schema_or_server_request')
        m,p=event['method'],event['params']
        if not isinstance(p,dict) or p.get('threadId') != thread:
            raise Refusal('thread_mismatch')
        if terminal is not None:
            raise Refusal('event_after_terminal')
        if m=='turn/completed':
            value=p.get('turn',{})
            if value.get('id') != turn or value.get('status') != 'completed' or value.get('error') is not None:
                raise Refusal('turn_failed_or_mismatch')
            if 'items' in value and value['items'] != [ended, final]:
                raise Refusal('terminal_item_inventory_mismatch')
            terminal=value
            continue
        if p.get('turnId') != turn:
            raise Refusal('turn_mismatch')
        if m in ('item/started','item/completed'):
            item=p.get('item',{})
            if item.get('type')=='commandExecution':
                if item.get('command')!='printf TELEMETRY_OK' or item.get('cwd')!='/work' or item.get('source','agent')!='agent' or item.get('pluginId') is not None:
                    raise Refusal('unexpected_native_action')
                if m=='item/started':
                    if started is not None or item.get('status')!='inProgress' or not isinstance(item.get('id'),str) or not item['id']:
                        raise Refusal('duplicate_or_invalid_start')
                    started=item
                else:
                    if started is None or ended is not None or item.get('id')!=started['id'] or item.get('status')!='completed' or type(item.get('exitCode')) is not int or item['exitCode']!=0 or item.get('aggregatedOutput')!='TELEMETRY_OK':
                        raise Refusal('native_command_result')
                    ended=item
            elif item.get('type')=='agentMessage' and m=='item/completed':
                if final is not None or ended is None or item.get('text')!='DONE' or item.get('memoryCitation') is not None or item.get('questions'):
                    raise Refusal('native_final')
                final=item
            else:
                raise Refusal('unexpected_native_item')
        elif m=='thread/tokenUsage/updated':
            if usage is not None:
                raise Refusal('multiple_usage_updates_need_review')
            u=p.get('tokenUsage',{});usage=u.get('last')
            fields={'inputTokens','outputTokens','cachedInputTokens','reasoningOutputTokens','totalTokens'}
            if not isinstance(usage,dict) or not fields <= set(usage) or set(usage)-fields-{'cacheWriteInputTokens'} or any(type(v) is not int or v<0 for v in usage.values()):
                raise Refusal('native_usage_missing_or_invalid')
            if u.get('total')!=usage or usage['cachedInputTokens']>usage['inputTokens'] or usage['totalTokens']!=usage['inputTokens']+usage['outputTokens']:
                raise Refusal('native_usage_inconsistent')
        else:
            raise Refusal('unknown_native_event')
    if any(x is None for x in (started,ended,final,usage,terminal)):
        raise Refusal('incomplete_native_receipt')
    return usage, started['id']


def validate(events, thread, turn, receipt):
    usage, tool_id = _validate_native(events, thread, turn)
    # Native aggregatedOutput combines streams; never invent separate stderr proof.
    if receipt != {'events_sha256':digest(canonical(events)), 'stdout':'TELEMETRY_OK','stderr':'','tool_id':tool_id}:
        raise Refusal('independent_stream_receipt_missing_or_mismatch')
    return usage


def validate_combined_proposal(events, thread, turn, *, synthetic_opt_in=False):
    """Owner-approved toy-only evidence policy; explicit synthetic opt-in only.

    Historical function name retained. Never satisfies separate-stream criterion.
    """
    if synthetic_opt_in is not True:
        raise Refusal('combined_output_proposal_disabled')
    usage, tool_id = _validate_native(events, thread, turn)
    return {'runnable':False, 'approved':False, 'usage':usage, 'tool_id':tool_id,
            'evidence_policy':'toy_combined_output_v1', 'evidence_policy_approved':True,
            'combined_output':'TELEMETRY_OK', 'stdout':None, 'stderr':None,
            'independent_tool_stream_proof':False}


def review_attempt(transport, directory, binding, pre, post, now, end, receipt):
    if type(transport) is not FakeTransport:
        raise Refusal('live_transport_requires_separate_coordinator_review')
    try:
        fresh(pre,now,binding)
        reserve(directory,binding)
        transport.deadline=now+CAP_SECONDS
        thread=transport.request('thread/start',requests())['thread']['id']
        turn=transport.request('turn/start',requests(thread))['turn']['id']
        if not isinstance(end,(int,float)) or not now<=end<transport.deadline:
            raise Refusal('whole_tree_deadline')
        usage=validate(transport.events,thread,turn,receipt)
        fresh(post,end,binding)
        if post['observed_at']<now or set(pre['windows'])!=set(post['windows']):
            raise Refusal('post_receipt_mismatch')
        return {'runnable':False,'fake_transport_pass':True,'usage':usage}
    finally:
        transport.close()


def dispatch_live(*args, **kwargs):
    raise Refusal('live_dispatch_disabled_pending_coordinator_review')
