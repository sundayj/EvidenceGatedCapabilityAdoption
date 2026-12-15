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
## Actual Windows launcher-supervisor seam (offline fake only)

The next check calls the unchanged `runner.bounded_process` used by the launcher,
with a fixed Python controller and fake app-server child. It does not call the
live dispatch entry or native Codex. No consumed reservation, staged runtime,
manifest, or production guard is changed. Native Goal control was unavailable;
this was continuous engineering against the requested objective, not native Goal
activation.

Reproduce from the repository root on Windows with the existing Python environment:

1. Confirm the research branch and a clean checkout. Keep the disposable guest
   stopped. This check needs no guest, provider, account, network route or login.
2. Run `.harness-local/venv/Scripts/python.exe research/harness/rehearse_lifecycle.py check`.
   The fixed CLI creates temporary directories, starts the fake controller using
   the real launcher supervisor, and exchanges synthetic thread/start and turn/start
   frames over pipes. Only SystemRoot/WINDIR are inherited into the fake process.
3. Expect nine JSON receipts: response_first, event_first, missing, after_ack,
   failed, malformed, foreign, rejected, stall. All report one_submission=true,
   provider_invoked=false and runnable=false. Only stall reports watchdog_timeout=true.
   Missing reply remains an unbound candidate; EOF after acknowledgment has no
   terminal outcome; explicit rejection and malformed/foreign refusal stay distinct.
   Terminal failed is not success. No second submission or replay exists.
4. In stall, the fake child writes a static readiness marker then really sleeps
   for 30 seconds while its controller blocks on the pipe. The independent two-second
   supervisor deadline ends it. A test-only WindowsJob subclass queries actual job
   membership just before close and opens synchronization handles, in memory only.
   At least controller and child must be alive there; all observed process handles
   must subsequently signal termination within two seconds. This observes process
   death rather than merely disappearance of an output file. No process IDs are
   persisted. The subclass does not change job configuration or termination behavior.
5. Rerun focused regressions with `-m unittest discover -s research/harness -p`
   for `test_pending_lifecycle.py`, `test_lifecycle_recorder.py`,
   `test_ack_diagnostics.py`, and `'test_toy*.py'` using the same Python executable.
   Inspect `git diff --check`. Temporary synthetic files are removed by the check.

Observed: all nine CLI cases passed; 3 pending-correlation, 3 lifecycle/transfer,
2 diagnostic and 33 toy guard tests passed. Records contain only fixed labels,
booleans, enum outcomes and journal timing; fake IDs/items/frames are not journaled.
Synthetic submission-count files contain only thread/turn labels. Captured stdout
is the sanitized verdict and client stderr is asserted empty.

Limits for reuse by another family: replace only fixed synthetic frame builders
and validate that family's documented correlation/terminal semantics separately;
never infer provider admission from lifecycle receipts. This qualifies the actual
Windows bounded-process helper with a controller/client tree, not the full Linux
unshare/relay/credential boundary or native startup/telemetry. Those prior controls
were not rerun; no Linux, arbitrary breakaway-process, authenticated isolation or
model-execution claim follows. A family using another OS must qualify its own
supervisor cleanup and transport seam before use. Journal-failure and competing-ID
refusal remain covered by the existing focused replay tests. Neither historical
consumed attempt's ambiguity is resolved. No study readiness or fresh live attempt
is authorized by this result.

### Observer failure cleanup follow-through

The test-only ObservedJob.close now calls the base close in `finally`, including
when job membership observation or process-handle acquisition raises. The check
waits for observed process handles and releases every opened synchronization
handle in a separate `finally`, including assertion failures. No production
supervisor or live guard changed.

The same CLI now passes 11 cases: the original nine plus observer_error and
wait_error. Both use the real stalled fake controller/child and two-second cap.
Observer_error injects a fixed exception after acquiring process handles but
before base close; wait_error injects an assertion after checking termination.
Both verify base closure, at least two observed processes terminated, successful
release of all opened synchronization handles, and exactly one synthetic turn
submission. Observer_error reports watchdog_timeout=null because the supervisor
result did not return; it does not invent a returned timeout receipt. Injection
qualifies exception cleanup, not an actual Windows API failure. The unchanged
toy guard suite also passed all 33 tests. No guest or native runtime was started.
