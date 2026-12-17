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

## E8 — Linux study delta candidate (2026-12-16)

**ADAPT** the E7 test only for the existing disposable Linux boundary. **HOLD**
Linux qualification pending an owner run. The containing commit's 16-source
[LF inventory](linux-study-candidate-file-hashes.json) has canonical sorted
compact-map SHA-256 `28583e60ad40a1f20c7cd84752f4e0718c03d8aef136a946f540229bd050cd1a`.
Compared every candidate LF Git blob with E7: 15/16 unchanged; only
`test_study_adapter.py` differs (SHA-256 `4c9f327532904001cf368e5feac3c244b6859271a2a38cf7893d5027346477e4`).
The original E1 inventory is not overwritten.

Reuse existing `runner.bounded_process`, Linux monitor stderr classifier,
inert relay and verification. New explicit `test_study_adapter.py check-linux`
requires root and only loopback in outer and inner network namespaces; each
case uses existing `unshare --net --pid --fork --mount-proc` containment.
Same 26 E7 cases, positive relay before invocation and refused relay after
cleanup on each case, independent exact-stage `pgrep` checks for both
`test_study_adapter.py` worker/server and `rehearse_lifecycle.py`
relay/stdout-holder. A failed inventory query, survivor, missing or mismatched
receipt or late final worker output is not success. Retain exact historical
timeout-only monitor diagnostic rule. No production code change or new
launcher. Windows no-relay receipts explicitly show null process observation.

Local CPython 3.14.3 (Windows), from research/harness:

```powershell
python -B -m unittest -v test_study_adapter.StudyTests.test_linux_boundary_and_inventory_fail_closed test_study_adapter.StudyTests.test_fake_subprocess_cases test_study_adapter.StudyTests.test_frame_bounds_and_startup test_study_adapter.StudyTests.test_observation_refusals
git diff --check
```

Exit 0, 4/4 tests, 26/26 pipe cases within the suite, 34.978s; mocked
negative boundary and inventory checks (non-root, extra interface,
observed survivor, query error, unexpected stderr) refuse. No real Windows
relay or independent Windows process-handle check; E7 denial preserved.

Owner-only disposable guest rehearsal: use the same reviewed E1 private
stdin-only staging wrapper adapted to this 16-file inventory, run
`/usr/bin/unshare --net /usr/bin/python3 <private-stage>/test_study_adapter.py check-linux`
with the documented stopped personal guest, no host mappings, no provider
route and bounded outer timeout; require all 26 exact sanitized case receipts
and exit 0, followed by 11 focused tests (test_toy_dispatch and the three
pure study checks above), source hashes unchanged, independent staged process
absence, scratch cleanup and designated guest stopped. Host VerifyOnly and
guest-wrapper Python compilation checked before handoff; no WSL launch from
the restricted environment. No Linux result is claimed until that evidence
is obtained. No old E1 rehearsal replay.

Remaining: S3/S5 BLOCKED and S6/S7 HOLD. No change to native protocol support,
hard resource cap, runtime/context/grader isolation, fresh observations or
reviewer prerequisites. No native client, live turn, provider admission
inference, historical replay, smoke, pilot, merge or billing/auth activity.

## E9 — Owner-run Linux study qualification (2026-12-16)

**ADOPT** the exact E8 fake containment result within its demonstrated scope.
**HOLD** live/study. Owner supplied sanitized terminal output from the prepared
PowerShell wrapper `EGCA-Linux-Study-Rehearsal.ps1`. Reconciled against
[candidate cac9933e](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/cac9933e3e911184dc106983c76dfdd0d95accdf),
the 16-file [LF inventory](linux-study-candidate-file-hashes.json), canonical
map SHA-256 `28583e60ad40a1f20c7cd84752f4e0718c03d8aef136a946f540229bd050cd1a`,
and locally rehashed wrapper SHA-256
`7b400391abc5322de15f092d9c57fa65a0c186df0cedaaf5af0288bf6a90ab66`.
This is owner-observed output, not a second agent-executed guest run.

| Observation | Owner receipt |
| --- | --- |
| Host and staged source hashes | 16/16; exact candidate and map |
| Isolation precheck | passed |
| Study cases | 26/26 in predeclared order; 2 synthetic qualifications, 24 expected refusals |
| Actual positive cases | response_first, event_first |
| Refusal cases | missing, after_ack, failed, malformed, foreign, rejected, conflicting, bad_id, duplicate_rpc_id, duplicate_turn_id, journal_intent, journal_ack, trailing_frame, stdout_held, stall, missing_usage, bad_usage, regressed_usage, unknown_item, bad_edit, terminal_inventory, duplicate_item, foreign_item, terminal_only |
| Watchdog | stdout_held and stall timed out; remaining 24 did not |
| Independent absence and relay | fake_processes_absent=true and relay_closed=true for all 26 |
| Replay/provider/authorization | no_replay=true, provider_route_used=false, runnable=false for all 26 |
| check-linux | exit 0, stderr_bytes=0, verified_cases=26 |
| Focused regression command | exit 0, 11 tests, 0 failures/errors/skips |
| Guest summary / wrapper | passed=true, stage_cleaned=true; wrapper exit 0 |
| Guest termination | terminate exit 0, stopped_verified=true |

The earlier Windows relay denial remains historical; Linux qualified the
changed study seam, not Windows relay access. Both consumed historical attempts
remain unresolved and consumed, no proof of provider admission. No new native
launch, account, authorization, or live activity. Evidence applies to the exact
E8 16-file source closure; subsequent documentation does not invalidate it.
Do not rerun E1 or E8 without a change affecting scope.

S3's scoped fake containment item is satisfied; S3 remains BLOCKED on
actual pinned native shapes, tool/context/grader isolation, and resource
enforcement. S5 remains BLOCKED; S6/S7 HOLD. Specifically, the existing
bounded_process starts a relative wait after process creation, writes raw
stdout/stderr directly to files, and reads whole captures for hashing. The
study Wire bounds inbound frames but does not cap all on-disk captures or
aggregate process resources. The synthetic deadline and successful teardown
are not hard absolute execution or resource caps. Next offline work:
review the exact pinned app-server schemas and qualify only needed shape
variants using fakes; define and test bounded capture and whole-process
deadline/cleanup separately, preserving the existing guard and scoped
qualification history.

## E10 — Native schema review and resource-limit delta (2026-12-16)

**REJECT** native terminal-only qualification; **ADAPT** existing supervisor
offline. Prior E9 remains evidence for its exact source, not the changed runner.
No native client, route, account, provider, smoke, pilot or live authorization.

### Pinned native source (not installed-runtime attestation)

Reviewed OpenAI Codex tag [rust-v0.154.0](https://github.com/openai/codex/tree/rust-v0.154.0).
Generated schema blob identities: TurnStartResponse
`95523694804b1aff90a733ed896475645ef517cb`, ThreadStartResponse
`0a9cc8b2aba949e38402a197cb8d5b8d9c4d7c98`, TurnCompletedNotification
`7db8c18c82325feee77876ed7172dae8125a4cd5`, ItemStartedNotification
`8432eb54378b7b74be629ccf347cebd5011c18c9`, ItemCompletedNotification
`f3caf84e969836edf66925346fadca3cd3754e03`, ThreadTokenUsageUpdatedNotification
`ff2cac5899a37af1ea2a2c1b5b2c798d922fd50b`. Native turn fields include
itemsView, error, timestamps and duration; item notifications have timestamps;
normal item variants and additional fields differ from the narrow exact fake
subset (userMessage, reasoning, plan, optional agent message fields, nullable
command output/exit code, file change move_path, usage modelContextWindow).
Do not silently ignore these or call the synthetic adapter native-compatible.

Actual [bespoke_event_handling.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server/src/bespoke_event_handling.rs#L1405-L1432)
(blob `2d3ff975f3069962544e343ff82771bd1548362d`) emits a terminal
summary of the last agent message or an empty notLoaded view, not the full
independent terminal item inventory required by E6. Startup similarly clears
items (176–184); tests 3661–3674 assert summary.
[thread_processor.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server/src/request_processors/thread_processor.rs#L3003-L3007)
(blob `9e28aef7b22ab9e1caf650c64d8910bd2c0caec8`) rejects ephemeral
thread/read includeTurns; 3527–3531 rejects ephemeral thread/turns/list.
The current E6 ephemeral/full-inventory combination is blocked on these
paths. Test correct-looking summary and notLoaded empty against existing
inventory cross-check: both refuse. No weakening to event-only proof.
Prospective alternative for separate review: one new non-ephemeral thread
per arm in a private isolated disposable store, bounded full-history readback
of exactly one turn (including pagination/complete inventory), compare rather
than substitute events, hash only allowlisted metadata, prohibit context reuse,
prove store isolation/destruction. This changes an E6 assumption; requires
owner decision and offline qualification before any staged authorization.
Do not implement/enable native route based on source review alone.

### Shared supervisor delta

Optional absolute monotonic deadline (remaining time after startup, no
successful result after deadline including cleanup and hashing); emergency reap
can run past deadline, not a success. Optional Linux per-file inherited hard
RLIMIT_FSIZE via fixed /usr/bin/prlimit exec of existing namespace monitor;
32 MiB maximum, refuse at exact cap even when child exits zero, bounded capture
hash reads. Historical callers retain defaults; live guard unchanged.
Actual study fake Linux worker verifies inherited soft/hard cap; Windows fake
uses deadline only. This is not a claim of aggregate disk quota, hard absolute
kill time, memory/CPU/PID cgroup containment, or containment against privileged
code; all remain required runtime design/pin/verification questions.
Missing prlimit, exceeded cap or invalid/expired deadline cannot qualify.

Windows CPython 3.14.3, research/harness:
```powershell
python -B -m unittest -v test_study_limits test_study_adapter.StudyTests.test_fake_subprocess_cases test_study_adapter.StudyTests.test_linux_boundary_and_inventory_fail_closed test_study_adapter.StudyTests.test_frame_bounds_and_startup test_study_adapter.StudyTests.test_observation_refusals test_toy_dispatch test_toy_controller.ToyTests.test_namespace_init_identity_and_reap test_toy_controller.ToyTests.test_linux_monitor_stderr_is_timeout_and_reap_bound
git diff --check
```
Exit 0, 18/18, 39.573s; 26/26 affected fake pipe cases inside suite.
Timing mocks confirm remaining wait and late-zero refusal; Linux-only hard
cap refused on Windows. Linux hard enforcement is UNOBSERVED, not a Windows
pass. New [17-file LF inventory](linux-study-limits-file-hashes.json) map digest
`8bb9881a82fd04468705c8244f387bc6845c0db25bb80f75be126f5c5c47cf07`; 14 unchanged E8 sources, runner.py and
test_study_adapter.py changed, test_study_limits.py added. No E1 rerun.

Owner-only isolated Linux delta: run existing study check-linux path (26 cases
affected by supervisor), focused 15 tests (E9 11 plus two pure deadline/schema
tests and two namespace/monitor regressions), and
`/usr/bin/unshare --net /usr/bin/python3 <stage>/test_study_limits.py check-linux`
(three fixed inert writer modes: under cap, stdout overflow, stderr overflow;
exact file sizes and independent absence; overflows refuse even on zero exit).
Require all exact sanitized receipts, clean exit, hash and isolation recheck,
stage removal and designated guest stopped. No Linux launch here.
S3/S5 BLOCKED, S6/S7 HOLD. Local telemetry cannot prove provider admission.

## E11 — Owner-run Linux resource qualification (2026-12-16)

**ADOPT** scoped E10 supervisor delta for synthetic qualification; **HOLD**
live/study. Owner supplied sanitized terminal output from
`EGCA-Linux-Study-Limits-Rehearsal.ps1` for exact published
[696a5206](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/696a52060953ed41b15e6e9ca55b4822a21f0bfa).
Reconciled the 17-file [LF source inventory](linux-study-limits-file-hashes.json)
canonical map SHA-256
`8bb9881a82fd04468705c8244f387bc6845c0db25bb80f75be126f5c5c47cf07`,
and independently rehashed 17/17 local LF sources and the prepared wrapper
SHA-256 `10157240d9b4c66ba7679a3bc9e28ec7fbad40085f36168381da1834631b912a`.
This is owner-run evidence, not an agent-executed WSL run.

Owner command (normal personal PowerShell): `& '<prepared-output-directory>/EGCA-Linux-Study-Limits-Rehearsal.ps1'`.
The exact staged Linux commands and focused test set are specified in E10;
no changes to the test source or wrapper since preparation.

| Observation | Owner receipt |
| --- | --- |
| Host and guest LF source hashes | 17/17, exact candidate/map; isolation precheck passed |
| Study check-linux | 26/26 expected cases, exit 0, stderr 0 bytes |
| Positive | response_first, event_first only (synthetic qualification) |
| Refusals | 24 expected, including terminal_only; stdout_held and stall timeout; all other 24 cases not timed out |
| Independent absence / relay | fake_processes_absent=true and relay_closed=true for all 26 |
| No replay / provider / execution | no_replay=true, provider_route_used=false, runnable=false for all 26 |
| Focused regressions | 15/15, exit 0, zero failures/errors/skips |
| Under cap | 4096-byte limit, [4095,0] stdout/stderr sizes, no refusal |
| Stdout overflow | [4096,0], refused |
| Stderr overflow | [0,4096], refused |
| Resource check | 3/3, exit 0, stderr 0 bytes; independent process absence and runnable=false in each case |
| Guest cleanup | summary passed=true, stage_cleaned=true; wrapper exit 0; designated guest terminate exit 0, stopped_verified=true |

This closes the E10 pending Linux delta, including inherited hard per-file
limit enforcement, at-cap refusal even on clean child exit, and affected
absolute-deadline supervision with actual fake watchdog and teardown. The
4 KiB test ceiling is not a new production limit. No proof of hard
whole-process kill time, aggregate disk quota, cgroup memory/CPU/PID
containment, privileged-code resistance, native schema fidelity, installed
runtime isolation or provider admission. Emergency containment may exceed
the success deadline and cannot qualify. E9 and E1 remain historical scoped
evidence; no unrelated rerun. No native launch, model call, account/provider
access, settings/billing activity, smoke, pilot or new authorization.

S3/S5 remain BLOCKED; S6/S7 HOLD. Next: offline review of the private
persisted-history alternative to reconcile full item inventory independently
of notifications, with owner acceptance of the change from ephemeral
thread assumptions before implementation; independently review aggregate
disk, CPU, memory and PID limits without weakening any existing safety
boundary. Do not substitute summary/event-only evidence or broaden scope
based on this pass.
