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

## Linux guest offline seam qualification

Starting at b6472c22d97d2d0945604655321cbbe1d83d3ee9, the existing disposable
WSL2 guest was used with Python 3.12.3 and kernel
6.18.33.2-microsoft-standard-WSL2. No native client, provider, credentials or
consumed attempt was accessed. Initial sandboxed WSL inventory returned
Wsl/E_ACCESSDENIED; the authorized elevated inventory worked. WSL also emitted an
existing unknown autoMemoryReclaim setting warning; no setting was changed.

The unchanged runner.bounded_process supervises unshare --net --pid --fork
--mount-proc, running the fixed fake controller/server plus a new inert Unix
socket marker service. The relay uses a separate session, so process-group cleanup
alone is insufficient; PID-namespace teardown contains it. Both outer and inner
network namespaces expose only loopback. The relay returns OFFLINE_RELAY and
cannot forward requests. Native frames travel over subprocess pipes, NOT through
the relay. This is an offline substitute testing co-lifecycle and containment,
not the actual authenticated squid/socat route, reduced-UID worker, native sandbox
or journal-FD privilege transition. The consumed production route is deliberately
not invoked. No broader topology or provider-admission proof is claimed.

Nine CLI cases passed: response_first, event_first, missing, after_ack, failed,
malformed, foreign, rejected, stall. Each recorded exactly thread then turn, with
no second submission. Early matching metadata binds only after the reply; missing
reply remains an unbound candidate. Terminal failure stays failure. The real
30-second child sleep was stopped by the two-second supervisor deadline. Every
case checked a positive relay handshake before teardown, connection refusal after,
and pgrep exit 1 for the exact temporary fake controller/server/relay path afterward.
Only exit status is retained, not process inventory. This complements, rather
than replaces, the Windows synchronization-handle proof. All code and per-case
temporary files were removed; guest stopped was independently read back.

### Reproduce without mounting a profile or research checkout

1. Use an already authorized disposable Linux guest; do not install or start a
   native app-server. Verify host-drive mounts absent and provider route down.
2. Transfer ONLY the 13 Python source names in
   [the LF hash inventory](evidence/linux-lifecycle-file-hashes.json) through the
   existing controller stdin/file-copy mechanism into a fresh root-owned 0700
   temporary directory. No fixtures, auth stores, logs, study products, histories,
   graders or manifests cross. These helpers import existing definitions; no native
   command branch or fixture evaluator is invoked. Compare every LF SHA-256 on
   both ends and reject extra/missing files. For this run the canonical compact
   sorted JSON hash-map SHA-256 was
   ef21af66956e5d37a62d747087f9793dcb0ea0e78be54363fcfb848686152e41.
3. The actual guest entry command, with only the fresh directory substituted, is:

   ```sh
   env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 timeout --kill-after=3 45 unshare --net python3 /tmp/egca-offline-lifecycle-b6472c2/rehearse_lifecycle.py check-linux
   ```

   Expect nine JSON receipts, all one_submission=true,
   relay_positive_then_refused=true, fake_processes_absent=true,
   provider_route_used=false and runnable=false. Only stall has watchdog_timeout=true.
   The enclosing 45-second cap is an engineering failsafe, not a study limit.
4. Verify no matching fake processes or provider socket remain. Remove only the
   resolved temporary directory after checking it contains the expected regular
   .py files and no symlinks; terminate only the designated disposable guest, then
   read back stopped state. Do not alter staging or either consumed reservation.
5. On the host, run the existing Windows `check` entry and focused pending,
   lifecycle, diagnostic, preflight and toy guard tests. A Unix implementation for
   another family must separately qualify that family's native protocol and
   isolation; substituting its payloads here is not study authorization.

The exact source inventory is the transfer boundary; the historical study
proposal/checksum remain byte-identical. See the prepared, non-executable
[four-arm readiness package](FOUR-ARM-READINESS.md) for remaining gates.

Host verification for this Linux extension: pending-correlation 3/3, lifecycle
3/3, acknowledgment diagnostics 2/2, preflight 10/10 and toy guards 33/33 passed.
The normal `runner.py run research/harness/proposed-smoke.json` still returned
real_launch_disabled and runnable=false. One Windows CLI recheck overlapped other
regressions and failed in wait_error with submission-count absent after cleanup;
startup completion was not proven for that case and the exact cause was not
established. A subsequent serialized CLI check passed all 11 cases without code
or timeout changes. Preserve the failed check as timing-sensitive negative
evidence, not a pass. No model/attempt retry occurred: all are new disposable fake
engineering fixtures. git diff --check passed.


## Actual launcher response-path integration (research only)

The qualification target is now `toy_dispatch.client_exchange` / `_protocol`,
not a parallel fake protocol controller. The existing fake app-server and
`runner.bounded_process` drive that path with synthetic, fixed evidence and the
existing `PendingRecorder` and `PhaseJournal`. The existing marker/tool/usage
validator remains separate from lifecycle correlation. A local short write is
refused without marking flush or replaying. Turn frames are bounded to 16,384
characters; malformed or unexpected envelopes are refused. The journal records
write intent, local flush, early candidate, matching acknowledgment, bound start,
and typed correlated terminal status separately. Early terminal metadata cannot
substitute for complete marker telemetry. A missing response never binds the
candidate; an error or timeout never implies that no inference occurred.

Historical activation guard, exact runtime inventory, proposal, original D pin,
and consumed attempt directories are unchanged. The historical activation
inventory intentionally refuses the new phase sequence even when fake telemetry
passes; no `outcome.json` is produced. New imported dependencies and new journal
inventory would need a separately reviewed future staging/activation contract;
this change does not authorize or qualify the old route. Journal failures stop
processing; cleanup is attempted even when logging itself fails. A failed journal
cannot be relied on to log its own failure. Private temporary files are deleted;
public receipts contain only allowlisted categories, phases and booleans, not
raw frames, identities, output, addresses, or credentials.

Windows reproduction (serialized, Python 3.14.3, from personal research checkout):

```powershell
.harness-local/venv/Scripts/python.exe research/harness/rehearse_lifecycle.py check
# Repeat for each of these focused patterns using the same Python executable:
# test_toy*.py, test_pending_lifecycle.py, test_lifecycle_recorder.py,
# test_ack_diagnostics.py, test_preflight.py
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p 'test_toy*.py'
git diff --check
```

The rehearsal includes reply-first, event-first, missing response, EOF after
ack, terminal failure, malformed, foreign, RPC rejection, conflicting turn IDs,
invalid IDs, journal intent/ack failures, and a real stalled child plus observer
and wait-failure cases. The journal-intent failure sends no turn; all other
cases send exactly one. The Windows stall test uses a test-only five-second cap
for the added relay startup (30-second fake child sleep), not a production cap.
The inert relay binds only loopback on an ephemeral port; it does not forward
traffic. The port is confined to the temporary test directory. A positive marker
handshake precedes cleanup; job membership and synchronization handles establish
termination, and a subsequent refused connection checks the local relay boundary.

Negative findings: the original 15-case Windows run without an added Windows
relay passed. Adding AF_UNIX on this Python build failed before the child started
(`socket.AF_UNIX` unavailable). A loopback version with a 0.3-second refused-
connection deadline timed out; this was not a verified refusal. The test-only
relay uses a longer bounded refusal check, never counts timeout as refusal.
The first guard regression run exposed stale synthetic fixtures and the expected
historical activation-inventory refusal; the revised assertions preserve closure.
The 15-case Windows check with loopback relay and three-second refusal deadline
passed. The five focused suites passed 52 tests (34 toy, 3 pending, 3 lifecycle,
2 ack diagnostics, 10 preflight). A broader 67-test run had 65 passes and two
environment errors: missing pinned Ponytail Git object in the single-branch copy
(subsequently fetched by exact SHA; reviewer-packet 2/2 passed on rerun) and an OS junction creation failure under the
managed sandbox. Junction qualification remains unverified here. The study runner
returned `real_launch_disabled` and `runnable=false`; governing preregistration,
proposal/checksum, D blob and historical outcome/postmortem are unchanged.
Linux WSL inventory returned E_ACCESSDENIED in the managed sandbox. The prior
Linux namespace/relay rehearsal is historical evidence only. Do not reuse its
old 13-file digest inventory for the changed imports; regenerate and review the
exact allowlist before any future Linux offline run. No full authenticated
route, provider admission, actual native client, or study telemetry is qualified.

Readiness decision: HOLD. A distinct future one-shot diagnostic could distinguish
local EOF, RPC error, malformed response, journal failure and matching terminal
telemetry, but cannot prove provider admission or resolve either past attempt.
Do not rerun to prove admission. Independent review, Linux exact-seam repetition,
new reviewed runtime/inventory and authorization, protected route, fresh account
and headroom observations, and all four-arm readiness gates remain outstanding.


## Independent follow-up: post-terminal pipe and ambiguous JSON review

Reviewed research baseline `259d6585df2846d9bfb4daca373c78913e0482f4` against
`client_exchange`, `_protocol`, pending/typed recorders, journal, marker validator,
`runner.bounded_process`, fixed route, activation-inventory refusal, preflight,
and the frozen readiness/preregistration contract. The active issue was unassigned
and the branch had not advanced. The existing personal checkout could not be
written in the managed sandbox; the writable personal-repository copy was checked
out at the exact fetched baseline. No company workspace, desktop controls, guest
credentials, native executable, consumed-attempt data or provider was accessed.

The two new fake-only cases exercise the actual `client_exchange`, not a simulated
return value. The fake emitter sends valid terminal telemetry before either
continuing with an unexpected frame or spawning an inert pipe holder:

- `trailing_frame`: direct child exits cleanly, stdout closes, journal contains
  `telemetry_validated` followed by refusal (`post_validation`), and the final
  exchange refuses `unexpected_notification`. One submission; no success receipt.
- `stdout_held`: the descendant demonstrably holds a real stdout pipe, signals
  readiness and sleeps 30 seconds. The direct child actually exits with code zero
  and the launcher observes its wait. The existing whole-tree watchdog consumes
  the stalled exchange: `telemetry_validated` is present, client cleanup has not
  started, captured worker stdout is empty, exactly one submission occurred, and
  all observed Windows Job handles signal termination. The inert loopback relay
  is reachable first and then refuses a connection. The targeted reproduction
  returned `timeout=true`, exit code zero, elapsed 5.02 seconds. An early assertion
  requiring nonzero exit was therefore wrong; the controller already refuses
  `timeout OR nonzero exit`. The character bound on the trailing read is not a
  deadline. No new thread, subprocess watchdog, timeout or live guard is needed;
  `client_exchange` must be used under the existing whole-tree supervisor.

A separate actual-path defect was reproduced before fixing: JSON with duplicate
RPC IDs (wrong then valid) or nested turn IDs (conflicting then valid) was accepted
as acknowledged and `telemetry_validated`, exactly once, due to last-value-wins
parsing. The shared frame decoder and diagnostic reader now reuse the existing
`preflight.load_record`, rather than introducing another strict JSON parser.
Duplicate members at any nesting level and literal nonfinite JSON are refused.
The regression asserts neither acknowledgment nor terminal telemetry is recorded
for either malformed identity, and that a duplicate-id RPC error is classified
as malformed, not a genuine rejection. Existing protocol validation and all live
guards, time limits and activation inventory are unchanged.

### Exact new Linux source-transfer inventory (not executed on Linux)

Use the new [13-file LF hash inventory](evidence/linux-launcher-review-file-hashes.json),
not the historical 13-file inventory above: names and digests differ. Its canonical
compact sorted JSON map SHA-256 is
`4bd4872115e5d75090083e93aa6562a08cb468d0f27312caec8b32bf42fb3d0a`.
The inventory follows the actual fake launcher import closure, including the test
fixture builders and shared preflight parser. The unrelated lazy runner CLI imports
`handoff` and `reviewer_packet` and their artifacts are excluded. Recompute hashes
from the recorded revision, normalize source to LF, verify all names and SHA-256
values and absence of extra files before running. No profile, auth, receipts,
fixtures, graders, checkout, history or real launcher configuration is transferred.

Linux inventory attempt: `wsl.exe --list --quiet` returned exit 1, Access is denied,
`Wsl/E_ACCESSDENIED`. No elevation, workaround or guest startup was attempted.
Consequently **zero new Linux cases were verified**. In an already authorized,
disposable personal Linux guest, use the earlier offline network/host-mount/provider
checks and exact new allowlist, stage only those 13 regular Python files in a new
0700 directory (no symlinks/extras), and run:

```sh
env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 timeout --kill-after=3 90 unshare --net python3 /tmp/egca-offline-launcher-review/rehearse_lifecycle.py check-linux
```

Substitute only that fresh verified stage directory. Expect 17 cases; `stall` and
`stdout_held` must time out, the latter after an observed clean direct exit and
no final worker receipt. The holder uses a separate session on Linux to exercise
PID namespace teardown rather than mere process-group cleanup. All 17 require
positive-then-refused relay and exact staged process-pattern survivor check (now
including `stdout-holder`). This is an unexecuted Linux command, not a claimed pass.
No real authenticated route, credential/FD transition or provider admission is
qualified by the fake rehearsal. The existing watchdog bounds time, not arbitrary
startup response allocation; this is not a general hostile-transport resource cap.


### Results and decision

Final Windows reproduction used the existing Python 3.14.3 environment, in a
fresh temporary directory containing exactly the 13 LF-hashed source files.
`python <fresh-stage>/rehearse_lifecycle.py check` passed **19/19**; every source
hash matched after execution. All cases produced one synthetic turn except the
journal-intent fault (zero). Both duplicate-identity modes now refused before
acknowledgment. Both post-terminal cases passed the final-receipt checks.
Reproduce focused host regressions serially from the repository root with
`.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p PATTERN`:
`test_toy*.py` (35), `test_pending_lifecycle.py` (3), `test_lifecycle_recorder.py`
(3), `test_ack_diagnostics.py` (2), `test_preflight.py` (10), and
`test_reviewer_packet.py` (2): **55/55 passed** after the shared-loader change.
`git diff --check` passed; original D blob, preregistration, frozen proposal and
checksum, watchdog, route, preflight, journal, lifecycle recorder and consumed
outcome/postmortem are unchanged. Guard regression asserts activation stays closed.
The source staging was a Windows-only verification of dependency completeness and
byte identity, not a substitute for Linux isolation qualification.

Decision: **HOLD / Repeat Linux offline qualification**, not another native run.
Adopt the strict JSON reuse and added fake-only cases at the verified Windows
scope. The two targeted concerns require no extra asynchronous timeout layer under
the supervised contract. A new one-shot live marker experiment could test whether
native protocol delivery supplies matching acknowledgment, complete correlated
marker/tool/usage telemetry, clean exit and trailing EOF under the exact future
runtime, but only if those unanswered native-fidelity questions justify it after
Linux, isolation, authorization and all other prerequisites clear. No live test
can retrospectively classify the consumed attempts or prove provider admission
from local telemetry. Do not rerun to prove admission; no live dispatch, pilot,
smoke, account setting change or main merge occurred.
