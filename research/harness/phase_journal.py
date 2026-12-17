"""Bounded controller-owned diagnostic journal; no provider payloads or identifiers."""
import json
import os
from pathlib import Path
import stat
import time
from runner import Refusal

PHASES = frozenset(('controller_started','worker_entered','native_started',
    'turn_started_observed','turn_candidate_observed','terminal_completed','terminal_failed','terminal_interrupted','thread_write_intent','thread_flushed','thread_acknowledged','turn_write_intent',
    'turn_flushed','turn_acknowledged','terminal_observed','telemetry_validated',
    'history_write_intent','history_flushed','history_reconciled',
    'refused','client_cleanup_started','client_cleanup_complete','client_cleanup_failed',
    'cleanup_started','cleanup_complete','cleanup_failed'))
REASONS = frozenset(('none','pre_start','before_turn','write_ambiguous',
                     'telemetry','post_validation','other','rpc_error','local_eof','unexpected_notification',
                     'unexpected_envelope','invalid_result_shape','journal_failure'))
MAX_RECORDS = 32
MAX_BYTES = 8192


class PhaseJournal:
    def __init__(self, fd, owner):
        self.fd = fd
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or (os.name!='nt' and
                (info.st_uid!=owner or stat.S_IMODE(info.st_mode)!=0o600)):
            raise Refusal('journal_ownership')
        self.records()

    @classmethod
    def create(cls, path):
        path=Path(path)
        info=path.parent.stat()
        owner=os.getuid() if os.name!='nt' else 0
        if path.parent.is_symlink() or (os.name!='nt' and
                (info.st_uid!=owner or stat.S_IMODE(info.st_mode)!=0o700)):
            raise Refusal('journal_directory')
        fd=os.open(path,os.O_CREAT|os.O_EXCL|os.O_RDWR,0o600)
        try:
            journal=cls(fd,owner)
            os.fsync(fd)
            if os.name!='nt':
                directory=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
                try:os.fsync(directory)
                finally:os.close(directory)
            return journal
        except BaseException:
            os.close(fd)
            raise

    @classmethod
    def inherited(cls, fd):
        # Root opens the fixed file before setpriv. Native children close all fds.
        return cls(fd,0)

    def records(self):
        os.lseek(self.fd,0,os.SEEK_SET)
        data=os.read(self.fd,MAX_BYTES+1)
        if len(data)>MAX_BYTES or (data and not data.endswith(b'\n')):
            raise Refusal('journal_incomplete_or_oversize')
        try:records=[json.loads(line) for line in data.splitlines()]
        except (ValueError,UnicodeError):raise Refusal('journal_invalid') from None
        if len(records)>MAX_RECORDS:raise Refusal('journal_record_limit')
        for r in records:
            if (not isinstance(r,dict) or set(r)!={'phase','reason','monotonic_ms'} or
                r['phase'] not in PHASES or r['reason'] not in REASONS or
                (r['phase']!='refused' and r['reason']!='none') or
                type(r['monotonic_ms']) is not int or r['monotonic_ms']<0):
                raise Refusal('journal_invalid')
        if any(a['monotonic_ms']>b['monotonic_ms'] for a,b in zip(records,records[1:])):
            raise Refusal('journal_clock_order')
        return records

    def append(self, phase, reason='none'):
        if phase not in PHASES or reason not in REASONS or (phase!='refused' and reason!='none'):
            raise Refusal('journal_label')
        records=self.records()
        if len(records)>=MAX_RECORDS:raise Refusal('journal_record_limit')
        record={'phase':phase,'reason':reason,'monotonic_ms':time.monotonic_ns()//1_000_000}
        data=(json.dumps(record,separators=(',',':'))+'\n').encode('ascii')
        size=os.lseek(self.fd,0,os.SEEK_END)
        if size+len(data)>MAX_BYTES:raise Refusal('journal_byte_limit')
        # A short/failed write remains visibly incomplete; never repair or truncate.
        if os.write(self.fd,data)!=len(data):raise Refusal('journal_short_write')
        os.fsync(self.fd)

    def refuse(self):
        phases=[r['phase'] for r in self.records()]
        if 'refused' in phases:return
        if 'telemetry_validated' in phases:reason='post_validation'
        elif 'turn_acknowledged' in phases:reason='telemetry'
        elif 'turn_write_intent' in phases:reason='write_ambiguous'
        elif 'native_started' in phases:reason='before_turn'
        else:reason='pre_start'
        self.append('refused',reason)

    def close(self):
        os.close(self.fd)


def mark(journal, phase):
    if journal is not None:journal.append(phase)
