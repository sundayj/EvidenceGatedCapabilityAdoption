# Consumed toy attempt and prospective diagnostic journal

The sole authorized toy attempt used commit
`dcc48b028ad36df61b069929184fae9c7bdd6fbe`. The coordinator reported a consumed
reservation, a route claim, a non-timeout failure and the worker's generic refusal
receipt, with no successful outcome file. Cleanup and stopped guest state were
reported separately. The attempt remains consumed: no retry, replay, reset or
retrospective successful qualification is permitted.

The furthest established stage is the Python worker's caught-exception path.
The old handler mapped failures before native startup, after a turn write, and
after telemetry validation to the same sanitized output. An offline in-memory
demonstration reproduced that ambiguity. Neither turn submission nor absence of
inference follows from the receipt. Unchanged coarse usage and zero-credit
observations cannot reconstruct token/tool telemetry or prove no included use.
No exact root cause is available from that retained evidence.

## Bounded prospective change

`phase_journal.py` stores only fixed phase/refusal labels and integer monotonic
milliseconds. It allows at most 32 records and 8192 bytes, creates a new file
exclusively, checks ownership/type/permissions, and fsyncs every appended record.
On POSIX creation also fsyncs the parent directory. It refuses a malformed,
oversized or torn tail without truncating or repairing it. It never records IDs,
paths, prompts, model/tool text, credentials or exception messages.

The existing controller/worker lifecycle has optional journal hooks. Prospective
Linux wiring uses a controller-created file in its protected directory and fd 4
opened before privilege reduction. Controller writes occur before supervision and
after the supervised tree is gone; trusted worker writes occur between them.
These writers are serialized, not concurrent. The native subprocess closes extra
descriptors, so this journal descriptor is not passed to native tools. No separate
execution framework or provider adapter was added.

Phases distinguish worker/native entry, thread and turn write intent, local flush
return, matching acknowledgement, terminal observation, telemetry validation,
refusal, and cleanup. Client cleanup has separate labels from outer controller/
relay cleanup. Failure to write diagnostics never skips client cleanup. A failed
intent append prevents the corresponding send. Refusal categories are selected
from recorded boundaries, never copied from arbitrary exception text.

Interpretation remains conservative:

- A complete pre-start/before-turn refusal path can establish that this code did
  not reach a turn write; an absent or incomplete journal alone cannot.
- Write intent without a later boundary is ambiguous: a crash can occur before
  or after the write. Local flush return is not provider acceptance.
- Acknowledgement means a matching native protocol response was observed. It
  does not independently prove provider execution or consumption.
- Missing cleanup completion is unknown, not success. Client completion is not
  whole-tree/relay completion. Durability assumes normal filesystem fsync
  guarantees; no power-loss qualification is claimed.

Both public toy `dispatch` and `worker` entry points now unconditionally refuse
because the authorization was consumed. Prospective wiring remains unreachable
through the CLI. Existing reservation/freshness/evidence checks remain in place;
the study launcher and immutable study inputs are unchanged. There is no journal
flag or positive synthetic record that reopens either live entry point.

## Offline validation and limits

Run from the checkout:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p 'test_toy*.py' -v
```

Tests cover pre-start failure, lost response after one write, unsupported events,
post-validation refusal, successful/failed cleanup, journal-write failure before
send, fixed label rejection, size/count limits, exclusive creation and torn tails.
Fake request counts stay at most one; existing reservation/reentry tests remain.
Positive synthetic evidence cannot launch or reserve through the closed entries.
All 28 focused toy tests passed in 5.480 seconds; whitespace checks passed.

These tests use local temporary files and existing fake fixtures. No WSL startup,
provider/model call, guest storage access or actual reservation manipulation was
performed. The journal was not installed into the guest. POSIX root/fd inheritance
and a future real run are not newly qualified by Windows offline tests. A future
attempt requires separate authorization and review; the original reservation and
receipts must remain unchanged. This change cannot recover the past attempt's
missing boundaries or identify its exact failure.
