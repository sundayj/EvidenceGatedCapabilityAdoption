"""Sanitized local acknowledgment diagnostics; no dispatch or provider access."""
from preflight import load_record
from runner import Refusal
from rehearse_supervision import response

CATEGORIES=frozenset(('local_eof','rpc_error','unexpected_notification',
                     'unexpected_envelope','invalid_result_shape','journal_failure'))

class DiagnosticFailure(Refusal):
    def __init__(self, category):
        if category not in CATEGORIES:raise ValueError('invalid_category')
        self.category=category
        super().__init__(category)

class ObservedReader:
    def __init__(self, stream, identity, allowed):
        self.stream=stream;self.identity=identity;self.allowed=allowed
        self.category='unexpected_envelope'
    def readline(self):
        self.category='unexpected_envelope'
        line=self.stream.readline()
        if not line:self.category='local_eof';return line
        try:
            value=load_record(line)
            if isinstance(value,dict):
                if 'method' in value and value.get('method') not in self.allowed:
                    self.category='unexpected_notification'
                elif (set(value)=={'id','error'} and type(value['id']) is int and
                      value['id']==self.identity and isinstance(value['error'],dict)):
                    self.category='rpc_error'
        except (ValueError,TypeError):pass
        return line

def read_ack(stream, identity, kind, allowed=()):
    """Same strict reader; classify refusal without retaining raw messages or IDs."""
    reader=ObservedReader(stream,identity,allowed)
    try:value=response(reader,identity,[],allowed)
    except Exception:
        raise DiagnosticFailure(reader.category) from None
    try:
        identifier=value[kind]['id']
        if not isinstance(identifier,str) or not identifier:raise ValueError()
    except (KeyError,TypeError,ValueError):
        raise DiagnosticFailure('invalid_result_shape') from None
    return value

def journal_step(operation):
    """Caller still must clean up; journal failure cannot reliably journal itself."""
    try:return operation()
    except Exception:raise DiagnosticFailure('journal_failure') from None

def receipt(failure):
    if type(failure) is not DiagnosticFailure:raise ValueError('typed_failure_required')
    return {'category':failure.category,'provider_admission_known':False}
