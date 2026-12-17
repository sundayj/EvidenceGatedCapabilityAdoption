# Prospective one-time native telemetry diagnostic

**Decision: HOLD live execution; adopt this contract for offline review only.**
This is a non-executable proposal, not a manifest, staging plan to execute now,
reservation, activation, or authorization. No attempt identity or directory is
allocated. Governing [readiness contract](../self-ablation-harness-readiness.md),
[preregistration](../egca-self-ablation-preregistration.md) at
`3c14bd949e84116b1792d8ad08a15701fe0da1c6`,
[four-arm readiness](FOUR-ARM-READINESS.md) and
[common settings decision](COMMON-SETTINGS-DECISION.md) remain in force. Tracker:
[issue #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21).

## 1. Question, evidence and scope

Would the exact future pinned native app-server, on one fresh ephemeral thread
and one unrelated constant-marker turn, deliver a matching RPC acknowledgment,
complete correlated terminal/tool/usage telemetry, clean exit and stdout EOF
under the reviewed isolated whole-tree watchdog? A well-classified refusal is
also informative about the local boundary; it is not successful qualification.
One observation is not a reliability estimate, a treatment result, a quota
estimate, an inference receipt or a demonstration of provider admission. **No
local journal event, absence of usage change or successful marker can prove
provider admission or resolve either consumed historical attempt.** If admission
is the actual question, reject another live attempt absent authoritative new
observability. No hook, extra model call or separate telemetry channel is needed.

Evidence baseline: published `e8414082ad2dfaf494fa8037c3415485cfaaafc1`,
tree `45f0e9dcbb06d38e4c452c3524de92189f809c8c`, identical to owner-tested local
`85110f4cf434b1eb69f2d999dab84f797be58b76`.
[Final qualification](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7785494305)
records 17/17 Linux fake cases, 16/16 in-stage regressions, 13/13 LF source hashes,
no second submission, verified isolation, process/relay absence and guest stopped.
The earlier Windows 19/19 and 55/55 tests at `ea6f6f5` were not rerun at the
Linux-tested revision. Do not repeat the qualified Linux suite without a change
that invalidates its evidence. Preserve the earlier [Windows review](LIFECYCLE-RECORDER.md)
and these Linux negatives rather than silently replacing them:

- [Partial 15/17](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7782593486)
  and [reproduction](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7782712784):
  post-watchdog relay connection succeeded; later absence did not prove immediate teardown.
- [Diagnostic](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7782999312):
  `stdout_held` later refused within 6 ms, no marker received; independent `stall`
  had nonempty worker stdout. Its contents were not established. Neither qualified.
- [Candidate refusal](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7785180771)
  and [diagnosis](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7785273446):
  init-first SIGKILL and pidfd reap corrected the boundary; both timed-out cases
  had immediate relay refusal, absent processes, empty worker/client streams;
  the monitor emitted exact 54-byte `unshare: sigprocmask unblock failed: Invalid argument\n`
  (exit 1). The fake-only check accepts that exact diagnostic only for timeout,
  verified reap and exit 1; never as a success. Final full run passed.
- Historical `dcc48b028ad36df61b069929184fae9c7bdd6fbe`: generic consumed failure,
  no outcome, furthest turn state unknown. `42f6bd428b45e202b7c58e017340a52c6ccea6ff`:
  thread acknowledged, turn intent/flushed, no durable turn acknowledgment,
  consumed_no_retry. Prior zero credits/reload-off observations did not establish
  inference or admission. See [postmortem](TOY-ATTEMPT-POSTMORTEM.md) and
  [outcome](TOY-INSTRUMENTED-OUTCOME.md); do not reopen raw captures or reservations.

## 2. Exact prospective seam and minimum inventory

Reuse the existing `toy_dispatch.dispatch_instrumented` controller entry
(CLI selector `dispatch-instrumented`), `toy_route.sh` fixed route,
`runner.bounded_process`, `instrumented_worker`/`_journaled_worker`/`_worker`,
`client_exchange`/`_protocol`, `PendingRecorder`/`Recorder`, `PhaseJournal`,
`ack_diagnostics` and `toy_native_adapter`. Reuse `finalize` for strictly bound
post-observations only after a verified outcome; no new transport, launcher or
retry mechanism. The native child is the absolute pinned client, app-server mode,
strict config, stdio transport, no shell interpolation, closed inherited fds.
This names the code seam, **not an invocation**. Existing
`dispatch` and `worker` refuse, and `dispatch-instrumented`, `worker-instrumented`
and `finalize` refer to a consumed fixed path. Do not invoke, redirect, clear or
reuse those historical entry points/paths. Before a separate authorization,
review an explicitly fresh fixed deployment/identity of the same seam, including
route and descriptor binding, reject old identities, and update only the future
activation schema and success-sequence check. No deployment/path/digest/identity
for that activation is approved here. No historical guard or staged file changes.

The current minimum import/route closure below is **source evidence**, not an
installed-runtime attestation. Compute SHA-256 over raw LF Git blobs under
`research/harness/` at `e8414082`; all 12 match the inspected tree. The ten historical
`FILES` plus `ack_diagnostics.py` and `lifecycle_recorder.py` are necessary;
`rehearse_supervision.py` eagerly imports two existing fixture builders, so include
those module files rather than refactor. No test invocation, fixture data, study
source, grader, hidden tests, Git history, or `rehearse_lifecycle.py`/`test_toy_dispatch.py`
is needed at native runtime. The latter two stay in the 13-file offline inventory
(map SHA-256 `4cc11c7fa7741e32008ae4710d11e4256ba515b8237d112aeffc68a641b2be60`).
Lazy unrelated runner CLI paths are not allowed entries. Source-map compact
sorted JSON SHA-256: `6ed747ba9070eb353bb160c6e6ad8f8883be47a54e37bdeecaa6dc14dfb21773`.

| File | Baseline SHA-256 |
|---|---|
| ack_diagnostics.py | `106a5978bd8a0dd9f358c2a3c78129d371845d78d03d977a4185e04e38d93546` |
| lifecycle_recorder.py | `fa122c1b2de568778c4c349a1f4b9d9726b217cc52666eb428da3c952e8d08e6` |
| phase_journal.py | `627a21e4c7ae5ce78fffc8a1bc0a7d9a31d7aa56858b8473cf4702ab778172e7` |
| preflight.py | `c238985e5dc2cec22f20a2c30d8cc3cc0f4d105b6ff0cc2c37f1f2a1c819af63` |
| rehearse_supervision.py | `df7ac5155251239feafbdb309594f8e885e8d826966312497364bf242be1075d` |
| runner.py | `346d0679a0424f7218aaf4a2415e26f86bbf9367c8533502b3ad2508a8b51c26` |
| test_toy_controller.py | `e1665bf0a2a927b719d569cf819ee34918d8e6b8e5d61ffda02d45919ec1eed5` |
| test_toy_native_adapter.py | `b37042792db4713e08efc50dfa593a703dedfba2f5a9d86819cb3735e0485edc` |
| toy_controller.py | `5c390e2f2a0ae3445eb7dcbdf35305ca835f06850290df04bad9a39a339b70cd` |
| toy_dispatch.py | `a5769771b5cd65ad57f0c6697eccd36e9a3bfd179ccb51d692493a4519c591c1` |
| toy_native_adapter.py | `c52d4e0c13cfdbe21f3eae4ba00621185ed86d8a89309e0c67bf70d9cf1bfd47` |
| toy_route.sh | `25dd0eafe9e50acdda9efbbf5322dc68e7ca1be0e2088ef66e9d4195b9add489` |

Future values must be independently recorded and bound to the canonical runtime
digest, and the complete pre/post evidence to its exact reviewed digest. The
table is deliberately not machine-ready. **Every unresolved value is a blocker.**

| Runtime item | Candidate and status |
|---|---|
| Native client | Linux x64 Codex 0.154.0, historical binary SHA-256 `3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022`; actual future bytes/version/architecture/strict-config behavior unverified, BLOCK |
| Bundled bwrap | Historical SHA-256 `01fb705f067bd5365b63d8ad2323a61c8d007733ca5e649437e086f3fb9935d8`, root-owned regular 0755, no symlinks; actual helper and other loaded executable/dependency closure unverified, BLOCK |
| Final native config | Historical SHA-256 `cc17cdda3adcfb03b4db6035a8e8cfa3b7d6fb6f3420bfdd7f23382c346d1428`; actual effective strict config, no unreviewed layers, named `egca-guarded` read-only/network-denied profile, exact execution gate and empty integration/skill/hook inventory unverified, BLOCK |
| Runtime/base and route | Exact guest/image, kernel/PID namespace/pidfd behavior, Python stdlib, shell, sandbox tool runtime and route utility/dependency versions (unshare, setpriv, ip, ss, squid, socat, pgrep and required base utilities), trust store, approved proxy config digest, trusted controller/worker paths and effective environment; no version/image/digest asserted for future install, BLOCK |
| Source and binding | Current 12-file baseline verified; new activation paths and smallest reviewed changes below will require rehashing all deployed LF bytes, root ownership/read-only code/no extras, binding schema including helper/tool policy/runtime/route/identity; actual installed bytes and final binding unverified, BLOCK |
| Marker and settings | Exact `adapter.PROMPT` UTF-8 SHA-256 `c413ff328b0fcd4eac12eed7338a5b302fbb6e28ca88c20ace9556a621483e38`; one `printf TELEMETRY_OK`, final `DONE`. Candidate explicit model `gpt-6-astra` alias (immutable snapshot unknown), medium effort, `serviceTierForTurn=default`, no provider/model fallback. Prompt source verified; fresh authenticated catalog/actual effective settings, time-bounded alias risk and approval unverified, BLOCK |
| Recovery, budget and evidence | Zero controller retry/reconnect/replay/resume, one fresh thread and at most one turn. Historical built-in connection recovery only if newly accepted within the same cap; zero-retry override of built-in provider previously refused. Cannot assert one provider-side request. Fresh account/credit/headroom, deadline, independent authorization unverified, BLOCK |

An exact-argv *execution* gate is required before inference, not merely detection
after a tool runs: only the trusted shell marker in the empty read-only `/work`,
no other commands, argument/wrapper variants, writes, reads or network tools.
[Staging negative](evidence/telemetry-staging-20261214.md) demonstrated a
non-marker command could execute inside the old sandbox and six bundled skills
were discoverable in a fresh signed-out profile. The later historical authenticated
empty-integration/zero-enabled-skill and credential-denial observations in
[controller review](TOY-CONTROLLER-REVIEW.md) are not new pins. Require exact
effective inventory and positive/negative controls at the actual execution
boundary, fail closed on missing/malformed policy or alternate tool. If existing
capabilities cannot enforce it without expanding the trusted surface, HOLD for
an explicit design decision; do not settle for post-hoc detection or broaden
permissions. [Hook review](HOOK-OBSERVATION-REVIEW.md) found no qualified private
receipt channel; no hook or trust bypass and no journal fd exposure to the client.

## 3. Success contract and failure semantics

One future authorization, one exclusive fsync'd fixed controller reservation,
one fixed route claim, one ephemeral thread, exactly one `turn/start` local
submission for a positive case. Bind the reviewed evidence and authorization to
the future fixed identity before reserve. No turn if any precondition fails. Any
reservation, partial reserve or ambiguous write consumes that authorization;
never clear, repair, resume, retry or allocate a replacement identity to recover
the result. A complete pre-turn refusal can attest no local turn-write path was
reached; absence of a journal or missing acknowledgment cannot. Do not infer
provider-side request count from one controller submission.

Require complete, durable, ordered journal with unique phases except permitted
candidate observations on refusal paths. The existing bounded `PhaseJournal`
(32 records, 8192 bytes, root-owned 0600, exclusive creation, fsync append and
creation directory; monotonic ordering) holds only phase/reason/monotonic_ms.
No repair/truncation, raw IDs, prompts, paths, frames, credentials, exception
text or tool/model output in diagnostics. Root opens fixed evidence fd 3 and
journal fd 4 for the reduced-UID trusted worker, serialized controller/worker
writers, both descriptors denied to native/tool descendants (`close_fds=True`).
Independently validate ownership, provenance, completeness, and actual denial.

Prospective success inventory, in order (each once; bracketed phase optional
only for event-first):

1. `controller_started`, `worker_entered`, `native_started`. Require exactly
   initialize (matching RPC id 0, pinned protocol/version) and initialized;
   remote control must stay disabled. Only the existing at-most-once exact
   bundled-bwrap startup warning, after helper pin/ownership validation, may be
   accepted. No unsolicited request, new warning, or unknown notification.
2. `thread_write_intent`, `thread_flushed`, `thread_acknowledged`: matching RPC
   id 1, fresh valid thread ID, any early thread notice consistent.
3. `turn_write_intent`, `turn_flushed`, [`turn_candidate_observed`],
   `turn_acknowledged`, `turn_started_observed`: exactly one matching RPC id 2
   result with server-assigned valid ID (1–128 ASCII token characters per existing
   recorder); fresh bound thread, no conflict. Response-first omits candidate;
   event-first buffers only metadata and replays after the matching result. Candidate
   is not acknowledgment; missing or conflicting reply leaves it unbound/refused.
4. `terminal_completed`, `telemetry_validated`: correlated start and completed
   terminal, no error, matching item inventory when provided; exactly one native
   command start/completion with same item ID, agent source, approved command
   and cwd, exit 0, exact aggregate marker; exactly one final message `DONE`,
   no other tool/item, optional deltas bound to item/thread/turn and exactly match
   if present. One complete consistent usage update (`last=total`, nonnegative
   integer input/output/cached/reasoning/total and optional cache-write; cached
   no greater than input, total=input+output). No invented zeros, no duplicate
   data, no unknown events. Early terminal before reply cannot satisfy the live
   validator: complete marker/tool/usage evidence is required, not replay metadata.
5. `client_cleanup_started`, `client_cleanup_complete`, `cleanup_started`,
   `cleanup_complete`: these labels alone are **not** success. `client_exchange`
   must close input, observe direct client exit 0, then actual stdout EOF with
   no trailing frame/partial text, and return normally before worker publishes
   one exact allowlisted result. Outer result must be zero exit, not timed out,
   validated single worker result, no unexpected supervisor output, independent
   route/socket/listener and entire process-tree absence, no missing phase or
   refusal. On normal success both EOF and clean exit follow from the reviewed
   return path plus final receipt (no new journal vocabulary required); absence
   of a final receipt cannot be repaired by an earlier `telemetry_validated`.
6. Only after cleanup, matched fresh post-observations and immutable outcome
   bound to this exact run, independently reviewed by the coordinator, can the
   diagnostic be classified `local_telemetry_qualified` (proposed description,
   not a runnable state or new schema). Existing policy `toy_combined_output_v1`
   reports separate tool stdout/stderr as null and independent stream proof false.
   Native app-server stderr is not tool stderr; `_worker` currently discards it,
   so the fake client's empty stderr observation cannot be claimed for native.
   No success on partial artifacts.

The historical controller's exact success inventory still expects
`terminal_observed` rather than `turn_started_observed`/`terminal_completed`,
and does not allow the candidate phase. It intentionally fails even a successful
fake exchange ([test_toy_activation.py](test_toy_activation.py)). Preserve that
negative; future distinct binding must qualify the exact two positive sequences
above, final receipt/EOF/cleanup and post-binding, not relax to a subset check.

Stop/refuse if any identity is absent, foreign, malformed, conflicting,
duplicated (including duplicate JSON keys), invalid/nonfinite frame, unsupported
notification/server request, explicit RPC error, disconnect/EOF before completion,
terminal failed/interrupted, extra tool/action, marker/output/delta/usage mismatch,
unexpected trailing bytes, journal/receipt write or ownership failure, timeout,
resource bound exceeded, process survivor, relay reachable, configuration or
evidence drift, or owner withdrawal. Use existing sanitized categories
`local_eof`, `rpc_error`, `unexpected_envelope`, `unexpected_notification`,
`invalid_result_shape`, `journal_failure` where substantiated; other phase-based
refusals stay conservative. Journal failure may prevent its own refusal record:
fail closed, attempt independent cleanup regardless, never infer success. A lost
reply after flush, or early event without matching reply, is ambiguous local
submission, not provider admission or no-inference evidence. Timeouts and
nonzero supervisor exits cannot become success; retain unknowns and no replay.

## 4. Prerequisites and deadline, all prospective

- **Isolation and route:** dedicated personal disposable Linux guest with host
  automount/interop off, no host/research/profile/history/grader sources mounted,
  no company credential, clean ephemeral context and blank read-only marker
  workspace. Only the precisely reviewed read-only WSL driver system resource
  may be excepted from ambiguous 9p refusal. Controller-only restricted route,
  fixed allowlisted authenticated native egress, isolated network namespace with
  loopback only, no direct IPv4/IPv6/default route, no tool access to relay,
  credential stores, fd 3/4, history, host, grader or writable higher-trust files.
  Deny all optional integrations, skills, hooks, memories, web search and
  approval/escalation/elicitation; never/user approvals. Test owning-reader
  positives and actual denied controls without inference when separately approved.
  No API key, alternate provider, fallback, or new credential scope. Inert fake
  relay evidence does not qualify the authenticated route/FD transition.
- **Freshness and headroom:** distinct future owner-approved binding, fresh
  account-matched personal ChatGPT subscription native observation plus owner
  usage UI, each at most 30 seconds old at reserve, startup and pre-turn gate.
  Require ordinary included usage explicitly allowed, finite numeric zero
  spendable credits, auto-reload off, complete applicable window inventory with
  integer used percent 0–15 and reset strictly beyond the 60-second cap (candidate
  historical toy ceiling, not renewed authorization). Require actual catalog alias,
  effort/tier and settings in the same reviewed window. No unidentified/missing
  windows, boolean zero, stale, changed account/route/settings, positive credits,
  reset crossing, fallback or purchase. After teardown, obtain fresh matched
  observations after outcome finish, same binding/account/window identities and
  reset epochs, still below ceiling, zero credits/reload off/eligible; usage may
  change within bounds, do not infer attribution. Missing/unknown/drift refuses.
  The present guard validates each receipt but does not independently reconcile
  pre/post window identities/reset values; explicitly qualify that comparison.
  `zero_credit_observation_v1` is observation-based, not a provider spend cap;
  paid fallback unavailable/unverified, shared-account races remain. Percentage
  is not tokens or a four-arm capacity estimate. No account or provider access now.
- **60 seconds:** monotonic whole-process budget from immediately before launching
  the route/namespace, includes startup, one turn, native built-in recovery if
  separately accepted, EOF and normal teardown. No controller reconnect, repeat
  submission, idle extension or deadline refresh. Require verified success and
  teardown inside 60 seconds; otherwise timeout/refusal, terminate namespace init
  with the existing pidfd watchdog and verify reap and route/process absence.
  Mandatory bounded emergency cleanup may continue after deadline only for
  containment, never more inference or success. Current helper starts a clock
  before Popen but waits a full relative timeout after startup and has bounded
  post-timeout reap/grace; it does not yet prove a hard absolute wall-clock
  success budget including cleanup. Review the minimal remaining-deadline
  accounting in the same helper/entry, including startup and cleanup; fail
  closed if time is exhausted and verify the exact tighter boundary with fakes.
- **Bounded input/capture:** existing turn reader caps each line at 16,384
  characters, pending metadata at two records and retained events at 32; strict
  JSON loader rejects duplicate keys/nonfinite values. Startup reader has an
  unbounded line/notification allocation and raw capture reads may be large;
  verified elapsed watchdog is not an arbitrary resource cap. Before approval,
  bound these within the existing reader/capture seam and private disk/memory
  budget, with explicit finite limits and fake refusal tests; no speculative
  broadening of native schemas. Restrict artifacts (including capture files) to
  trusted controller; publish only allowlisted counts, categories, digests and
  booleans, never raw native captures, IDs or account details.

## 5. Minimum prospective work and go/no-go

| Gate | Evidence now | Next evidence (no execution authorized here) |
|---|---|---|
| Existing lifecycle/refusal/timeout seam | PASS, exact Linux 17/17 + 16/16; Windows historical | Reuse; no repeat solely to reproduce existing evidence |
| New distinct fixed activation, binding, exact phase/receipt inventory, post-observation reconciliation, absolute deadline and finite startup/capture limits | BLOCK, specific static gaps above | Review smallest changes in existing modules only, use the existing fake server for delta-specific positive and negative cases through actual controller path; do not replay consumed attempts or refreeze historical proposal |
| Runtime/image/config/helper/route/source pins and FD isolation; exact tool gate, zero enabled skills/integrations and no study context | BLOCK, historical controls only | Independent reviewed pin/qualification receipts; harmless non-inference controls on actual pinned runtime only under separate owner approval; stop on any mismatch, no hook shortcut |
| Fresh matched subscription, included headroom, alias/settings/recovery acceptance | BLOCK, no current observations | New owner-approved read-only evidence and binding just before any future dispatch; no billing/settings change or provider substitution |
| Native client turn fidelity | UNOBSERVED | Only the separately authorized one-shot marker could test actual order, ack, correlated complete native tool/usage/terminal, exit/EOF and cleanup; no guarantee of a positive observation |
| Provider admission / both historical attempts | UNOBSERVABLE from this seam | Reject a retry for this purpose; no inference attribution |
| Study readiness | HOLD | Separate common-settings/alias policy, runtime and grading qualification, reviewer neutrality/training, capacity, exact manifest and informed smoke authorization; not cleared by marker diagnostic |

**Recommendation:** GO for offline contract/delta review and non-executable
evidence preparation; NO-GO for seeking execution authorization now. Only after
all diagnostic-specific blocking inputs above are resolved and independently
reviewed, present the exact prospective manifest, remaining risks, one-turn/60s
ceiling, observation and stop rules to the owner for a distinct decision. A
native diagnostic would then have a materially new local fidelity question,
not a means to prove admission. If the gate cannot be closed economically or
the question changes to admission, stop rather than relax the contract. No
study run, pilot, enrollment, billing change, or main merge follows.

Preserve original D `20718957c333dcde9ddf0dbdb0dd36d7c73c9072`, governing
preregistration raw SHA-256 `fcd04d3671bedb18b33605cd5e1a7be5800a4be83c6a5f6ad75f1197fbc32755`,
and frozen proposal/checksum `e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba`.
Project decision and gate record only; no test suite, native binary, account
request, guest startup, provider call, activation/reservation, live guard or
study artifact change in preparing this note.

Review provenance: the personal GitHub connector verified current research head
`e8414082` and open/unassigned #21 with no intervening ownership claim. Direct
Git fetch was unavailable in the restricted environment; 17 selected remote Git
blob identities (controller/import closure, readiness/governing notes and offline
inventory) matched the local previously verified tree. Static review checked all
12 listed LF hashes, existing phase names, relative links, whitespace and the
frozen proposal/preregistration hashes. No executable qualification was rerun.

## 6. Offline gate review and decision — 2026-12-16

Reviewed against `e3ef29b208f6930df67dfa1f67a65d5ced3a602a`.
Local source tree `45f0e9dcbb06d38e4c452c3524de92189f809c8c`
matches E1; remote comparison from e8414082 to this head contains only the
contract and tracker Markdown. Issue #21 was open/unassigned with no newer
ownership claim. No existing Linux/Windows qualification was repeated.

### N2/N3: new counterexamples (synthetic only)

Five small probes ran on CPython 3.14.3 (Windows), exit 0. Each expected
`True` confirms an **undesired acceptance or missing bound**, not a gate pass:

| Probe | Observed |
| --- | --- |
| Startup result padding of 16,385 characters | Accepted; one synthetic turn write |
| 34 allowed startup status notifications | Accepted; no finite startup inventory |
| User agent codex/10.154.0 | Accepted by substring version predicate |
| Post-observation reset epoch changes with same runtime binding | Historical finalize accepts, with publication mocked |
| Simulated 61-second process elapsed, zero exit | Full 60-second initial wait and timeout=false; process launch mocked |

Reproduce from the exact source tree, in `research/harness`, with
`python -B -` and this stdin script (Windows for the mocked job branch).
All input is fabricated, stdout is in memory or a private temporary directory,
and the process launch and historical final receipt writer are mocked. No
actual launcher activation, reservation, native client or provider is used.

```python
import copy, json, io, tempfile
from pathlib import Path
from unittest.mock import patch, Mock
import runner as h, toy_dispatch as d
from test_toy_dispatch import evidence, frames, transport
r=evidence(); exact=h.digest(h.canonical(r))
# Startup frame and notification budgets (small bounded synthetic inputs).
v=frames(); v[0]["result"]["padding"]="x"*16385
p=transport(v)
assert d.protocol(p,r,exact,lambda:100)["combined_output"]=="TELEMETRY_OK"
assert sum(json.loads(x)["method"]=="turn/start" for x in p.stdin.getvalue().splitlines())==1
print("oversized_startup_frame_accepted",True)
v=frames(); v[1:1]=[copy.deepcopy(v[1]) for _ in range(33)]
p=transport(v); assert d.protocol(p,r,exact,lambda:100)["combined_output"]=="TELEMETRY_OK"
print("34_startup_notifications_accepted",True)
v=frames(); v[0]["result"]["userAgent"]="codex/10.154.0"
p=transport(v); assert d.protocol(p,r,exact,lambda:100)["combined_output"]=="TELEMETRY_OK"
print("version_substring_mismatch_accepted",True)
# Historical post-finalization accepts a reset drift, even if both observations individually fresh.
with tempfile.TemporaryDirectory() as t:
    root=Path(t); changed=copy.deepcopy(r); changed["pre"]["windows"]["primary"]["resets_at"]+=100
    (root/"outcome.json").write_text(json.dumps({"binding":d.binding(r["runtime"]),"finished_at":99,"status":"awaiting_fresh_post_observations"}))
    (root/"evidence.json").write_text(json.dumps(r))
    with patch.object(d,"ATTEMPT",root),patch.object(d.time,"time",return_value=100),patch.object(d.h,"write_new") as write:
        result=d.finalize(changed,h.digest(h.canonical(changed)))
        assert result["toy_receipt_qualified"] and write.call_count==1
    print("changed_reset_accepted",True)
# Never spawn: simulate launch taking 61s, then zero exit. Full wait still granted.
with tempfile.TemporaryDirectory() as t:
    root=Path(t); fake=Mock(); fake.returncode=0; fake.poll.return_value=0
    with patch.object(h,"WindowsJob"),patch.object(h.subprocess,"Popen",return_value=fake) as launch,patch.object(h.time,"monotonic",side_effect=[0.,61.]):
        result=h.bounded_process(["synthetic-never-executed"],root,{},60,root/"capture")
        assert fake.wait.call_args_list[0].kwargs["timeout"]==60
        assert result["elapsed_seconds"]==61 and result["timeout"] is False and result["exit_code"]==0
        assert launch.call_count==1
    print("over_deadline_zero_exit_not_timeout",True)
```

### Smallest prospective delta, not implementation authority

- N2: keep historical CLI selectors and fixed bindings unchanged; an explicitly
  fresh separately reviewed binding is needed before controller integration.
  For that future path only, reuse the existing exact phase inventory with
  the optional single candidate phase, reject any extra/duplicate/missing
  phase, require worker exit/EOF and independent teardown, strict one-result
  receipt parsing (including duplicate-key rejection), and compare the complete
  bound pre/post window name and reset maps, not just individually fresh
  receipts. Require exact pinned version identity rather than substring matching;
  verify actual user agent shape before choosing the implementation.
- N3: use the existing reader seam, not another transport: apply the existing
  bounded newline/strict-frame reader at startup as well as turn parsing and
  count every notification/delta, not only retained events. Candidate finite
  limits for review: 16,384 characters per frame, 32 startup notifications
  per reply, 256 total inbound frames, 64 KiB each outer raw capture. These
  are conservative candidate ceilings, not observed native maxima or an
  approved config. Reject rather than truncate. Bound the capture *while
  writing*, not only before reading; verify a platform-enforced limit or
  existing bounded capture facility with a fake overflow. If the existing
  seam cannot enforce the limit without a new subsystem, stop for design review.
  Keep resource bounds and deadline changes scoped to the future diagnostic,
  preserving other harness users' existing contracts. Use one monotonic
  absolute deadline and remaining-time wait; include startup, capture,
  controller cleanup/listener checks and process absence in success timing.
  Emergency cleanup stays mandatory even after expiry. A late zero exit is a
  refusal. No assertion that synchronous OS process creation itself can be
  interrupted by the current helper. Qualify bounded cleanup and refusal
  separately from the success deadline. Use existing fake app-server and
  watchdog with targeted positive/negative boundary cases, not a fresh
  execution stack. Do not claim E1 qualifies changed source.
- N4 is the decisive feasibility gate: actual native sandbox permitted
  NON_MARKER_CANARY; [supported-control follow-up](evidence/telemetry-controls-followup-20261214.md)
  found prefix allow also admits an extra argument, unmatched command has no
  decision, and empty-prefix deny is rejected. Hooks fail open on errors.
  [Final probe configuration](evidence/final-probe-config-20261214.md) qualified
  historical no-prompt/resource denials and disabled skills/features, but
  explicitly retained the possibility of other sandboxed commands under the
  earlier resource-bounded contract. That earlier scope does not meet the
  present exact-tool prerequisite. Do not confuse zero enabled skills with
  absence of installed skills or verified model context. No supported
  fail-closed exact execution gate for the pinned native client has been
  demonstrated. A wrapper, custom tool proxy, alternate runtime or weakening
  to post-hoc detection would change the question or trusted surface; reject
  those as automatic fixes. This is a bounded negative, not proof that all
  future versions or configurations are incapable.
- **EGCA decision: Adapt/stop.** N2/N3 gaps are now concrete and the smallest
  prospective deltas are identified, but leave implementation deferred while
  N4 is unresolved: modifying shared qualified code now would invalidate or
  require delta requalification without clearing the decisive prerequisite.
  No new executable configuration, activation binding or source artifact.
  Resume if authoritative evidence identifies a supported exact native tool
  control and a separately approved offline qualification scope, or the owner
  explicitly revises the prospective research question/contract after review.
  Do not seek authorization for a turn under the current failed prerequisite.

## 7. Pinned native tool-control feasibility — 2026-12-16

**Decision: Reject the investigated supported controls as a means of enforcing
this exact marker-only contract. N4 remains BLOCKED.** This is a static
release-source review plus existing actual-client negative evidence, not a
claim that every possible configuration is impossible. Current research tip
`e3a93d4d2b5020b2584a37642019b1e7c9780722`, issue #21 open and unassigned, no newer ownership claim.
No guest, binary, hook, account, login, provider, activation or turn invoked.

### Falsifiable capability question

Can the unchanged pinned Codex 0.154.0 retain the *native command-execution*
tool/event path and restrict every reachable model tool to exactly the marker
invocation, before execution, with fail-closed rejection, no escalation,
no sandbox bypass, no extra transport/adapter, and no other tool authority?
A prefix match, prompt instruction, sandbox-resource restriction, tool removal,
or controller rejection after execution is not that capability.

### Release-pinned evidence and decisions

The official repository `openai/codex`, ref `rust-v0.154.0`, was read via the
GitHub connector. The following paths and Git blob IDs make the inspection
reproducible. This is source evidence, not an installed-binary attestation.

| Candidate | Source and finding | Decision |
| --- | --- | --- |
| Existing execpolicy prefix rules plus never approval | [execpolicy README](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/execpolicy/README.md) blob `557e46fbed39631bd84eba696254db78cbc20873`; [exec_policy.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/core/src/exec_policy.rs#L770-L855) blob `21e414ed01b2040830790e8b486d17edd83309dd`: unmatched ordinary commands can be allowed with sandbox protection under Never. Explicit allow on every parsed segment can set sandbox bypass (lines 437–453). | Reject. Existing actual binary rule checks admit extra argv, unmatched marker variants lack a rule decision, and the empty forbidden prefix is rejected. A finite denylist cannot establish a universal exact allowlist. |
| UnlessTrusted or other approval policy | Same exec_policy.rs, lines 391–453, 799–855. UnlessTrusted prompts on unmatched normal commands; OnRequest/Granular can allow unmatched non-escalated commands. Prefix explicit allow can still bypass containment. | Reject as automatic substitution: changes no-prompt policy, requires a reviewed approval handling boundary and does not convert prefix matching into exact matching. |
| Disable shell or environments | [config.schema.json](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/core/config.schema.json) blob `2d5d268a678f81a5f59890bd1526a2da26287427` exposes boolean features.shell_tool; nested ToolsToml contains only request-user-input, plan and web-search settings, not general exact argv allowlist. [spec_plan.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/core/src/tools/spec_plan.rs#L1079-L1118) blob `01054b1b504811a5fee21d6bc083c1f5117d52ea`: shell registration returns early with no environment or disabled feature/type. Other core tool sources are assembled separately. | A disabling mechanism, not a marker-only native tool. Cannot test native shell/tool telemetry after removing the shell. No assertion that disabling shell disables every other tool. |
| Dynamic function tool or external MCP marker | [thread.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server-protocol/src/protocol/v2/thread.rs#L128-L151) blob `28ca20f7b4750d05bcbff175ae74d96cd830d3fe` exposes experimental environments and dynamicTools; the nonexperimental [ThreadStartParams schema](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server-protocol/schema/json/v2/ThreadStartParams.json) blob `8bf5ae8bef72a0769bc1b9f66f7ce4cc0148dcb7` lacks those fields. spec_plan.rs lines 309–331 and 1374–1402 register dynamic runtimes separately from native shell registration. | Reject for this contract. A custom callback/MCP tool has a different event/handling path and trusted surface; not evidence of native command execution. Experimental schema definitions do not establish a supported sole-tool gate. |
| Hooks or resource isolation only | Existing [supported-control follow-up](evidence/telemetry-controls-followup-20261214.md), [final config](evidence/final-probe-config-20261214.md) and [hook review](HOOK-OBSERVATION-REVIEW.md). | Reject as exact-argv enforcement: actual sandbox allowed non-marker command, hook error/timeout semantics and private receipt boundary unresolved. Keep scoped resource-isolation evidence; never imply it establishes exact command rejection. |

Search also surfaced newer main-branch tool policy code. It is not the pinned
release and was not used as evidence of an available capability. No version
upgrade, experimental endpoint invocation, policy relaxation or new trusted
component is justified by this review.

### Decision on the research question (prospective, not adopted)

The one-shot unrelated marker was a means of obtaining local native
acknowledgment/terminal/tool/usage fidelity evidence, not the scientific
self-ablation question. Its exact-action safety contract cannot presently be
met by the reviewed supported controls. Repeating a tool-free turn would
not prove tool telemetry; repeating the consumed toy would not prove provider
admission. Neither should substitute for the current blocked gate.

Recommend **stop investing in this exact-marker diagnostic unless authoritative
new supported-control evidence emerges**. Request a separate owner decision
on whether to retire this proposed diagnostic and plan study-relevant
native-fidelity qualification under an independently reviewed, genuinely
resource-contained common study runtime instead. This is a research-design
decision, not permission to loosen isolation, run a new diagnostic or move
directly to smoke. Such a plan would have to qualify actual tool/terminal/usage
and instruction-context evidence, authenticated isolation, untrusted generated
code/grader separation, fresh settings/headroom, deadline and no-replay
controls, and independent review before any separately authorized execution.
The five N2/N3 negatives remain valid for any future use of the affected
seam; fix and delta-qualify if that path becomes necessary. No acceptance
criteria are removed, and N7/S3/S6 do not pass from this decision.

After this bounded source search, further investigation into equivalent
prefix/prompt/hook variants has no proportionate evidence value without a new
candidate. Preserve both consumed attempts, prior proposal, original D,
historical guards, E1 and all negative findings. No tests or source changes
are required to record this static decision.

## 8. Owner retirement decision — 2026-12-16

**RETIRED, not qualified or authorized.** Owner approved retiring this exact-marker
proposal and defining study-relevant offline qualification. Sections 1–7 remain
historical evidence/negative findings; no proposed activation is to be implemented
or revived, either consumed attempt reused, or exact marker requirement weakened
to run a toy. The active [four-arm readiness contract](FOUR-ARM-READINESS.md#prospective-study-relevant-qualification--owner-decision-2026-12-16)
preserves shared safeguards and native fidelity as a study obligation. N2–N7
are retired; N1 remains qualified within E1. No native execution follows.
