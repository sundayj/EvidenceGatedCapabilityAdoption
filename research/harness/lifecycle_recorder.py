"""Offline-only typed lifecycle replay. No transport, dispatch or provider access."""
from ack_diagnostics import DiagnosticFailure, journal_step
from rehearse_supervision import decode_frame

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
                journal_step(lambda:self.journal.append('refused','before_turn'))
                self.rejected=True;return
            if set(frame)!={'id','result'}:raise DiagnosticFailure('unexpected_envelope')
            result=frame['result']
            if not isinstance(result,dict):raise DiagnosticFailure('invalid_result_shape')
            self._turn(result.get('turn'),False)
            journal_step(lambda:self.journal.append('turn_acknowledged'))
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
            journal_step(lambda:self.journal.append('terminal_observed'))
            self.terminal=status
        else:
            if self.started or self.terminal or status!='inProgress':raise DiagnosticFailure('unexpected_envelope')
            # Existing journal label describes local observation, not provider admission.
            journal_step(lambda:self.journal.append('turn_started_observed'))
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
