"""Pure prospective history reconciliation; no transport or native entry point.

The existing study item collector remains authoritative for observed events.
This checks a second, explicitly full, paginated-store response against them.
It does not establish installed native compatibility or storage isolation.
"""
from lifecycle_recorder import PendingRecorder
from runner import canonical, digest
from study_adapter import require


def history_request(thread):
    # A fresh thread has exactly one turn. Ask for two to detect an extra turn;
    # never follow a cursor, retry, resume, or accept implicit summary mode.
    return {'id':3,'method':'thread/turns/list','params':{
        'threadId':PendingRecorder._id(thread),'limit':2,'sortDirection':'asc','itemsView':'full'}}


def fresh_thread(thread):
    # Caller must independently validate the complete native startup envelope,
    # private store path and configuration. This checks only the history fields.
    require(isinstance(thread,dict) and thread.get('ephemeral') is False and
            thread.get('historyMode')=='paginated' and thread.get('turns')==[], 'history_thread_mode')
    return PendingRecorder._id(thread.get('id'))


def _turn(turn, identity, view):
    required={'id','items','status','itemsView','error'}
    optional={'startedAt','completedAt','durationMs'}
    require(isinstance(turn,dict) and required<=set(turn)<=required|optional and
            turn['id']==identity and turn['itemsView'] in view and
            turn['status']=='completed' and turn['error'] is None and
            isinstance(turn['items'],list), 'history_turn_shape')
    require(all(turn.get(k) is None or type(turn[k]) is int and turn[k]>=0 for k in optional), 'history_time_shape')
    return turn


def reconcile_history(thread_snapshot, recorder, items, terminal_frame, response):
    """Validate only synthetic inputs; use Wire.response(3) before this seam.

    Require a previously correlated terminal, not an invented turn binding.
    The result is intermediate telemetry, never a final worker receipt.
    """
    thread=fresh_thread(thread_snapshot)
    bound=recorder.bound
    require(bound is not None and recorder.closed and not recorder.broken and not recorder.rejected and
            not bound.broken and bound.ack and bound.started and bound.terminal=='completed' and
            recorder.thread==thread and recorder.request_id==2, 'history_unbound_turn')
    require(isinstance(terminal_frame,dict) and set(terminal_frame)=={'method','params'} and
            terminal_frame['method']=='turn/completed' and isinstance(terminal_frame['params'],dict) and
            set(terminal_frame['params'])=={'threadId','turn'} and terminal_frame['params']['threadId']==thread,
            'history_terminal_envelope')
    terminal=_turn(terminal_frame['params']['turn'],bound.turn,('summary','notLoaded'))
    summary=terminal['items']
    require((terminal['itemsView']=='notLoaded' and not summary) or
            (terminal['itemsView']=='summary' and len(summary)==1 and isinstance(summary[0],dict) and
             summary[0].get('type')=='agentMessage'), 'history_summary_shape')
    require(isinstance(response,dict) and {'data'}<=set(response)<= {'data','nextCursor','backwardsCursor'} and
            response.get('nextCursor') is None and isinstance(response['data'],list) and
            len(response['data'])==1, 'history_page_shape')
    backwards=response.get('backwardsCursor')
    require(backwards is None or isinstance(backwards,str) and 0<len(backwards)<=4096, 'history_cursor_shape')
    full=_turn(response['data'][0],bound.turn,('full',))
    for key in ('startedAt','completedAt','durationMs'):
        require(terminal.get(key)==full.get(key),'history_terminal_mismatch')
    # Summary is corroborating metadata only, never an inventory substitute.
    if summary:
        require(items.done.get(PendingRecorder._id(summary[0].get('id')))==digest(canonical(summary[0])),
                'history_summary_mismatch')
    return items.finish(full)
