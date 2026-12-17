# E7 — Study adapter/controller fake delta (2026-12-16)

Decision: **ADAPT** narrow fake protocol and controller receipt gate; **HOLD**
all native/study execution. Base `97808c03745e5466bc1ef1a7ada96a0dff8d3681`;
the containing research commit identifies the exact tested LF-normalized
sources below. It is not an activation, a manifest, or a native runtime pin.

## Scope and review

- Reuse the existing `toy_dispatch.client_exchange` exit, EOF and cleanup seam
  via a keyword-only protocol callback (historical default unchanged). No new
  production entry point. `runner.launch`, historical toy entry restrictions,
  preflight, recorder, journal and watchdog unchanged. Only the new test worker
  starts the existing Python fake server with synthetic requests and the strict
  exact fake user agent. No native executable or account is accessed.
- `study_adapter.py`: binary UTF-8 frames (1 MiB/10,000/32 MiB candidate inbound
  caps), strict JSON and startup response, monotonic success deadline, one
  thread/turn write-intent/flush/ack, pending recorder binding, strict correlated
  command/edit/message subset, explicit usage last/total with arithmetic and
  nonregression, terminal inventory equality, no exact-marker requirement.
  A nonzero command exit is study data. Results omit raw IDs, text, commands,
  paths and outputs. Unexpected schema is a refusal, not inference.
- Synthetic final controller gate reuses preflight and checks full journal
  order, zero exit/non-timeout, EOF via shared exchange, teardown input,
  bounded final receipt and deadline, same policy/manifest/window metric/reset,
  fresh <=30s observations and reset beyond block, post facts after finish.
  Fixture pre/post and teardown booleans are **not** authority or real
  process/relay evidence. Exclusive synthetic temp reservation refuses reentry.
- Review found the marker-removal fixture initially retained an old terminal
  message inventory: positive cases refused, as expected for a mismatch. Fixed
  fixture, not the validator. An earlier mixed-revision run during edits is not
  evidence. Changed to binary framing to count encoded bytes exactly; reran final
  revision. No change to frozen proposal, original D, or consumed attempts.

## Reproduce (personal Windows, CPython 3.14.3)

From `research/harness`:

```powershell
python -m unittest -v test_study_adapter test_toy_dispatch test_pending_lifecycle test_preflight
git diff --check
```

Final run exit 0: 25 tests reported, 24 passed, one explicitly skipped
relay-inclusive test, 39.676s. The pipe test covers 26 real synthetic
subprocess cases: response_first, event_first (3 tools including one failure,
2 usage updates each); missing, after_ack, failed, malformed, foreign, rejected,
conflicting, bad_id, duplicate_rpc_id, duplicate_turn_id, journal_intent,
journal_ack, trailing_frame, stdout_held, stall, missing_usage, bad_usage,
regressed_usage, unknown_item, bad_edit, terminal_inventory, duplicate_item,
foreign_item, terminal_only. All expected outcomes passed; exactly one turn
except pre-write journal intent failure (zero), no replay; missing reply
unbound; trailing/held stdout observed direct clean exit and intermediate
telemetry_validated but no final worker receipt; held stdout and stalled
child timed out inside existing Windows Job watchdog. No independent process
handle inventory or relay proof for this delta; pipe-case relay output is null.
The synthetic controller negatives include changed reset epoch, late zero exit,
missing cleanup, timeout, stderr, missing teardown input; quota negative
includes reset within block, stale facts, metric mismatch, missing window,
nonzero credits and oversized freshness policy.

Initial relay-inclusive attempt refused before submission because sandbox
loopback connection returned Windows `PermissionError [WinError 10013]`;
independent bind/listen/connect probe confirmed denial. No workaround or
settings change. The explicit relay check remains available in an appropriately
isolated, owner-authorized Windows terminal:

```powershell
$env:EGCA_STUDY_TEST_RELAY = '1'
try { python -m unittest -v test_study_adapter.StudyTests.test_fake_subprocess_with_relay }
finally { Remove-Item Env:EGCA_STUDY_TEST_RELAY }
```

This is fake-only and not a substitute for independent process absence or
Linux delta evidence. Do not run old qualification again merely for history.

## Source hashes and evidence transfer

SHA-256 of LF bytes:

| Source | SHA-256 |
| --- | --- |
| `study_adapter.py` | `2ba58eef94c8613bbbee5b3e6d50fd9c4784e969d40eebb9b2719f6c8e65aa0b` |
| `test_study_adapter.py` | `7592d5b73f417f13df2a21ddb3de281614ad167df19f8e594b0a95693c2be56a` |
| `toy_dispatch.py` | `351c3ccb4bca066089624d702054a14f645634c4fd721a2c207b807404404219` |

12/13 of the historical E1 inventory still match. The only changed E1 file
is `toy_dispatch.py` (two-line protocol selection seam); the historical inventory
and E1 evidence are unchanged and apply **only** to E1, not this revision.
Do not stage this delta using the old inventory. Recheck full source closure
and regenerate exact inventory before any future isolated Linux delta.

## Remaining gates / negatives

S3/S5 stay BLOCKED; S6/S7 HOLD. No new Linux check or WSL launch. Native
installed pins/tool policy, full version-specific shapes (including common
reasoning/plan/user-message and optional native fields not in the fake subset),
real context/readback and terminal completeness, isolated runtime/grader and
independent process/relay teardown unverified. Strict fake startup intentionally
refuses all unexpected notifications; native startup allowlist is not yet
implemented. Workspace path checks are lexical, not sandbox enforcement.
Outer shared watchdog uses relative wait and permits emergency reap;
absolute success check rejects expiry but does not implement an exact
whole-process hard kill deadline. The inbound frame budget is not a disk
write/capture/CPU/memory/PID quota. No final disk/stream limit or deployment
pin proof. Synthetic preflight prerequisite booleans are not actual
authorization; no authoritative pre-/post-observations, alias/drift
acceptance, reviewer training or prior-output absence. No launch authorization
or native qualification follows. Existing historical negative findings remain.
No local evidence proves provider admission, no replay of either consumed
attempt, no revival of exact-marker diagnostic. Next: scoped fake delta
containment/relay and Linux source closure, independent study shape review
and actual resource bounds before seeking any separately authorized live step.
