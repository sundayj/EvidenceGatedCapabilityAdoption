# Offline lifecycle recorder qualification

Recorder is a synthetic replay class, not a native transport or dispatch entry.
It reuses the bounded PhaseJournal and sanitized DiagnosticFailure. The only
journal vocabulary addition is turn_started_observed; staged/consumed copies
were not changed. Exact thread/turn/request identity is supplied by the trusted
synthetic controller; it is never inferred from agent text. Native integration
would require a separately reviewed correlation contract for server-generated
turn IDs; this replay does not supply one.

Pinned source: official openai/codex rust-v0.154.0 generated v2
TurnStartedNotification (57052afd9f767b3e62a5057550cc61ed558717cf) and
TurnStartResponse (95523694804b1aff90a733ed896475645ef517cb), plus coordinator's
verified TurnCompletedNotification schema. Notifications require threadId/turn;
turn status is inProgress/completed/interrupted/failed. Schema shapes do not
promise wire order or installed binary equivalence.

Replay accepts a correlated start notification before response, or response before
start. Completion is terminal outcome, never automatic success or provider proof.
Explicit RPC rejection differs from ambiguous EOF. Foreign/malformed frames,
duplicates, unsupported item/text notifications and invalid result shapes refuse.
No raw frames, tool/agent text, identifiers or paths are persisted. Journal failure
raises the existing sanitized category and cannot reliably journal itself. A
missing terminal receipt remains unknown; no replay or new attempt follows.

The new file-level isolation test applies the requested Harbor v0.28.0 separate
verifier design idea (no imported code or installed Harbor): known static Oracle
bytes pass, NOP/missing and wrong bytes refuse, and injected grader/tests/rubric/
private-receipt/credential canaries refuse as undeclared inventory. Only product.txt
crosses the successful handoff. These are synthetic integrity and selective-transfer
checks, NOT proof that an OS worker cannot read a host directory. Prior two-container
hidden/audit reverse-denial and read-only product results in QUALIFICATION.md are
reused, not rerun; prior WSL credential denial remains separate. No Docker or WSL
startup occurred. No real credentials or grader artifacts were accessed.

Reproduce from repository root:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_lifecycle_recorder.py
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_toy*.py
```

New tests: 3 passed (parameterized lifecycle and transfer cases). Existing guard
regressions: 33 passed. No native-session, client-disconnect process integration,
new container runtime or provider-admission qualification is claimed. Both consumed
attempts remain consumed; original activation/staging/preregistration are untouched.

## Pending server-assigned identity (offline extension)

PendingRecorder now takes only the acknowledged fresh thread and numeric RPC
request ID. Up to two early lifecycle metadata records (start, then terminal)
are retained, with IDs limited to 128 ASCII token characters and input frames to
16,384 characters. Items/text/arbitrary fields are not buffered. A matching RPC
result supplies the turn ID; conflicting candidates refuse before binding.
Only then are matching metadata events replayed into the existing recorder.
No acknowledgment means candidate observed on thread, never request-bound evidence.
Explicit RPC rejection remains distinct from transport death. finish seals replay;
no retry exists. Terminal failure remains failure and no result proves inference.

Tests use a fixed harmless Python emitter over actual subprocess pipes, response-
first/event-first ordering, early terminal, EOF before/after acknowledgment,
competing/foreign IDs, duplicate/out-of-order/malformed frames, explicit rejection
and journal failure. Timeout/transport-death stop reasons are simulated and sealed;
a stalled process watchdog was not newly qualified. The fixed emitter exits and is
waited with a three-second subprocess timeout. No native app-server is invoked.

Command: `.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_pending_lifecycle.py`.
Existing toy guard regression command above is unchanged. No frozen or staged
artifact, manifest, preregistration or consumed reservation was modified.
