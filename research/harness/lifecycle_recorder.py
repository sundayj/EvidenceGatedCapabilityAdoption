"""Typed local lifecycle correlation. No transport, dispatch or provider access."""
from ack_diagnostics import DiagnosticFailure, journal_step
from rehearse_supervision import decode_frame
from phase_journal import mark

class Recorder:
    def __init__(self, thread, turn, request_id, journal):
        if any(not isinstance(x,str) or not x for x in (thread,turn)) or type(request_id) is not int:
            raise ValueError('correlation_required')
        self.thread=thread;self.turn=turn;self.request_id=request_id;self.journal=journal
        self.started=False;self.ack=False;self.terminal=None;self.rejected=False;self.broken=False
    def feed(self,line):
        if self.broken:raise DiagnosticFailure('unexpected_envelope')
        try:self._feed(line)
        except Exception:
            self.broken=True
            raise
    def _feed(self,line):
        try:frame=decode_frame(line)
        except Exception:raise DiagnosticFailure('unexpected_envelope') from None
        if 'id' in frame:
            if type(frame['id']) is not int or frame['id']!=self.request_id or self.ack or self.rejected:
                raise DiagnosticFailure('unexpected_envelope')
            if set(frame)=={'id','error'}:
                error=frame['error']
                if not isinstance(error,dict) or type(error.get('code')) is not int or not isinstance(error.get('message'),str):
                    raise DiagnosticFailure('unexpected_envelope')
                if self.started or self.terminal:raise DiagnosticFailure('unexpected_envelope')
                journal_step(lambda:self.journal.append('refused','rpc_error') if self.journal is not None else None)
                self.rejected=True;return
            if set(frame)!={'id','result'}:raise DiagnosticFailure('unexpected_envelope')
            result=frame['result']
            if not isinstance(result,dict):raise DiagnosticFailure('invalid_result_shape')
            self._turn(result.get('turn'),False)
            journal_step(lambda:mark(self.journal,'turn_acknowledged'))
            self.ack=True;return
        if set(frame)!={'method','params'} or frame['method'] not in ('turn/started','turn/completed'):
            raise DiagnosticFailure('unexpected_notification')
        p=frame['params']
        if self.rejected or not isinstance(p,dict) or p.get('threadId')!=self.thread:
            raise DiagnosticFailure('unexpected_envelope')
        terminal=frame['method']=='turn/completed'
        status=self._turn(p.get('turn'),terminal)
        if terminal:
            if not self.started or self.terminal:raise DiagnosticFailure('unexpected_envelope')
            journal_step(lambda:mark(self.journal,'terminal_'+status))
            self.terminal=status
        else:
            if self.started or self.terminal or status!='inProgress':raise DiagnosticFailure('unexpected_envelope')
            # Existing journal label describes local observation, not provider admission.
            journal_step(lambda:mark(self.journal,'turn_started_observed'))
            self.started=True
    def _turn(self,value,terminal):
        if (not isinstance(value,dict) or value.get('id')!=self.turn or
            not isinstance(value.get('items'),list) or value.get('status') not in
            ('completed','interrupted','failed','inProgress')):
            raise DiagnosticFailure('invalid_result_shape')
        if terminal and value['status']=='inProgress':raise DiagnosticFailure('invalid_result_shape')
        return value['status']
    def eof(self):
        return {'started_observed':self.started,'response_observed':self.ack,
                'terminal_outcome':self.terminal,'explicit_rpc_rejection':self.rejected,
                'ambiguous_disconnect':not self.rejected and self.terminal is None,
                'recorder_refused':self.broken,'provider_admission_known':False,
                'qualified_success':False,'runnable':False}


class PendingRecorder:
    """Offline correlation: early events are candidates until the RPC binds them."""
    def __init__(self, thread, request_id, journal):
        self._id(thread)
        if type(request_id) is not int:raise ValueError('request_id_required')
        self.thread=thread;self.request_id=request_id;self.journal=journal
        self.pending=[];self.bound=None;self.broken=False;self.rejected=False;self.closed=False
    @staticmethod
    def _id(value):
        import re
        if not isinstance(value,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,128}',value):
            raise DiagnosticFailure('invalid_result_shape')
        return value
    def feed(self,line):
        import json
        if self.closed or self.broken or self.rejected:raise DiagnosticFailure('unexpected_envelope')
        try:
            if not isinstance(line,str) or len(line)>16384:raise DiagnosticFailure('unexpected_envelope')
            frame=decode_frame(line)
            if self.bound is not None:
                self.bound.feed(line);return
            if 'id' in frame:
                if type(frame['id']) is not int or frame['id']!=self.request_id:raise DiagnosticFailure('unexpected_envelope')
                if set(frame)=={'id','error'}:
                    e=frame['error']
                    if not isinstance(e,dict) or type(e.get('code')) is not int or not isinstance(e.get('message'),str):raise DiagnosticFailure('unexpected_envelope')
                    journal_step(lambda:self.journal.append('refused','rpc_error') if self.journal is not None else None)
                    self.rejected=True;return
                if set(frame)!={'id','result'} or not isinstance(frame['result'],dict):raise DiagnosticFailure('unexpected_envelope')
                turn=frame['result'].get('turn')
                if not isinstance(turn,dict):raise DiagnosticFailure('invalid_result_shape')
                identity=self._id(turn.get('id'))
                if self.pending and self.pending[0]['params']['turn']['id']!=identity:raise DiagnosticFailure('unexpected_envelope')
                recorder=Recorder(self.thread,identity,self.request_id,self.journal)
                recorder.feed(line)
                for event in self.pending:recorder.feed(json.dumps(event))
                self.bound=recorder;self.pending.clear();return
            if set(frame)!={'method','params'} or frame['method'] not in ('turn/started','turn/completed'):raise DiagnosticFailure('unexpected_notification')
            params=frame['params']
            if not isinstance(params,dict) or params.get('threadId')!=self.thread:raise DiagnosticFailure('unexpected_envelope')
            turn=params.get('turn')
            if not isinstance(turn,dict):raise DiagnosticFailure('invalid_result_shape')
            identity=self._id(turn.get('id'));status=turn.get('status')
            if not isinstance(turn.get('items'),list):raise DiagnosticFailure('invalid_result_shape')
            if frame['method']=='turn/started':
                if self.pending or status!='inProgress':raise DiagnosticFailure('unexpected_envelope')
            elif (len(self.pending)!=1 or identity!=self.pending[0]['params']['turn']['id'] or status not in ('completed','failed','interrupted')):
                raise DiagnosticFailure('unexpected_envelope')
            # Retain only bounded allowlisted metadata, never items or arbitrary fields.
            journal_step(lambda:mark(self.journal,'turn_candidate_observed'))
            self.pending.append({'method':frame['method'],'params':{'threadId':self.thread,'turn':{'id':identity,'status':status,'items':[]}}})
        except Exception:
            self.broken=True
            raise
    def finish(self, reason='eof'):
        if reason not in ('eof','timeout','transport_death'):raise ValueError('stop_reason')
        self.closed=True
        result=self.bound.eof() if self.bound else {
            'started_observed':False,'response_observed':False,'terminal_outcome':None,
            'explicit_rpc_rejection':self.rejected,'ambiguous_disconnect':not self.rejected,
            'provider_admission_known':False,'qualified_success':False,'runnable':False}
        result.update(candidate_observed_on_thread=bool(self.pending),request_bound=self.bound is not None and not self.broken,
                      recorder_refused=self.broken,stop_reason=reason)
        return result
