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

## E12 — Persisted-history candidate and aggregate resource boundary

**ADAPT** the prospective history design for offline review/qualification only
(owner agreed to the investigation and continuation). **HOLD** execution.
Base `364798401ecdb64ec35d6ca637b9f02357a667e5`, #21 open, no intervening owner claim.
No alteration to frozen proposal, D, historical guards or consumed attempts.
This is a prospective alternative to E6's ephemeral assumption, not an
activated manifest or final runtime/settings approval.

### Pinned-source decision: only the paginated store is a candidate

Same Codex `rust-v0.154.0` tag. In
[thread_processor.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server/src/request_processors/thread_processor.rs#L1434-L1437)
(blob `9e28aef7b22ab9e1caf650c64d8910bd2c0caec8`), default history mode
is paginated for a non-ephemeral thread when the store supports it. Explicit
unsupported paginated requests refuse (1158–1165); startup response
ThreadStartResponse blob `0a9cc8b2aba949e38402a197cb8d5b8d9c4d7c98`
has ephemeral and historyMode (legacy default). Require explicit non-ephemeral,
paginated and zero previous turns before turn start. No fallback or resume.
Legacy turns/list (3105–3141) reconstructs rollouts and may overlay live state:
reject for this candidate. Paginated turns/list (3205–3271) reads stored
turn rows and hydrates full items via store (3274–3313). Full hydration is
a compatibility path, not the default; source loops internally over item
pages, so outer byte/deadline/resource bounds remain necessary.

[Rollout policy](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/rollout/src/policy.rs#L94-L119)
blob `c82b5ce958c81b10c57d829951bf8fdee7efef6e` retains canonical
ItemCompleted in paginated mode and terminal/usage events. Legacy retains
a narrower event subset. [Local writer](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/thread-store/src/local/live_writer.rs#L309-L365)
blob `3c48136272acd090451d200dbeb4020d5cf147d2` flushes durable rollout
before SQLite materialization, which can lag on failure.
[Projection](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/thread-store/src/local/thread_history.rs#L430-L472)
blob `7b31841842672ec15cc14ff09349de04c5008136` stores item snapshot,
defensively updates duplicate IDs and tracks skipped projection ranges.
This is separate materialized history, not an independent provider audit;
both streams may share source failures. Reject lag/mismatch, don't poll,
repair, resume, substitute live overlay, or infer completeness of the
provider. Actual private store path, history mode, mapping and flush ordering
are unobserved on installed runtime; source review is not attestation.

Exact generated schemas: ThreadTurnsListParams
`924b8a9a8104ec7e579093ab983ca14f623a865b`, ThreadTurnsListResponse
`c8d1dd03548cad35ad9abbca850c87198615e621`, ThreadItemsListResponse
`d11f47942a69fb8ca4c447ea8cf961123e5dfa8c`.
Smallest candidate after matching turn/start ack and correlated completed
terminal: one `thread/turns/list` with bound thread ID, limit 2, asc, explicit
itemsView full. Require exactly one turn, same ID/status/error/time metadata,
explicit full and no next cursor; any second turn or continuation refuses.
Only one request, no pagination/replay/controller retry. Bare native summary
or notLoaded remains insufficient; verify summary item if present and exact
ID/digest inventory against already validated completed notifications using
existing Items.finish. Raw payload stays transient; existing final receipt
still requires clean exit, EOF, journal, verified teardown and post-observation.
Request ID 3 is only the fake proof allocation; future native startup/readback
IDs must be disjoint and matched. Terminal frame must be the same observed
frame and from same connection. No readback after ambiguous send. Do not
add native command or alter execution guard.

One new pure helper `study_history.py`, one new test module; no modification
of E11's 17-file tested source closure (17/17 local LF rehash matched).
The helper does not launch or send native RPCs and does not yet run inside
the actual study fake subprocess protocol. It validates a history projection
against existing PendingRecorder/Items; tests exercise existing bounded
Wire with in-memory frames, both response orders and both terminal views.
The complete native startup, item envelopes/variant translation, usage/
timing, final worker path, storage permissions, independent cleanup and
runtime isolation still require prospective qualification. No fake assertion
substitutes for these. Require each fresh per-arm private store and all
auxiliary state/DB/WAL/rollout paths to be isolated from tool commands, other
arms, auth, host and grader; no resume, memory reuse, external store, upload,
or retained raw history outside the permitted private stage. Destroy store
after inventory/allowed handoff and independently verify absence; failed
teardown stops. The private store design is candidate only until actual
boundary checks and final scientific review, identical across all four arms.

Windows CPython 3.14.3 from research/harness:
```powershell
python -B -m unittest -v test_study_history test_study_limits.LimitsTests.test_native_terminal_summary_cannot_substitute_full_inventory
git diff --check
```
Exit 0, 5/5 tests, 0.019s; 4 positive order/view combinations, 7 invalid
thread/binding, 18 invalid full page/summary, 5 missing/malformed/unexpected
wire response subcases; existing summary-only negative remains refused.
No process or model started. LF SHA-256 study_history.py
`4c5e70944f4800d4fc559cf3f9fd00cdde9cf987dd27dfb0428e532c7cbf61f8`;
test_study_history.py `9ec33985252cd3e32b84d35b7357d08e45876099894ebcfe2c2706487fdd588d`.
Existing 17 inputs unchanged, no E11 suite rerun.

### Aggregate resource design (candidate, not enforcement evidence)

Prefer kernel cgroup v2 and a single bounded disposable tmpfs storage budget
rather than per-process polling or custom filesystem quotas.
Authoritative reference: [cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html)
and [tmpfs](https://www.kernel.org/doc/html/latest/filesystems/tmpfs.html).
CPU bandwidth, memory and PID limits are hierarchical; memory.max can be
temporarily exceeded, pids.max counts tasks/threads and not administrative
migration, cpu.max is bandwidth not cumulative CPU time. Keep E11 absolute
deadline and existing PID namespace reap independently. Require a dedicated
child cgroup whose limits and actual process membership are read back before
running, no writable cgroup interface/capabilities exposed to worker, no
escape/migration, parent not modified. Use existing delegated subtree or
transient service if already supported; do not modify WSL settings, enable
systemd or globally enable controllers to get a pass. Refuse absent required
controller/delegation. Use cpu.max, memory.max, memory.swap.max=0, pids.max;
controller outside child, cgroup.kill where available, populated=0 and
independent process absence; observe cpu.stat, memory.events and pids.events
before/after, no silent overflow success. CPU throttling is bounded execution
data, not evidence of total CPU time; memory/PID limit hit or storage overflow
must refuse final qualification even if task catches the error.
Use private mount namespace and one capped tmpfs (explicit size, nr_inodes,
noswap where supported), no new host bind, read-only base, every writable
path contained: work, home, temp, DB/WAL/rollout, captures and scratch with
ownership separation; verify no writable escape and unmount/absence. Do not
claim tmpfs caps all memory or physical host storage unless actual boundary
verified; controller-charged pages must also be finite. Preserve separate
read-only grader and private receipt protection.

Before choosing between direct dedicated cgroup and existing service manager,
need actual guest read-only capability receipt. Prepared
`EGCA-Linux-Resource-Capabilities.ps1` (SHA-256
`fedf74d37b9e9296c48a4e996b1de3623f2c7858d5cae586601fa863190a319c`)
reuses E11 isolation and stopped-guest checks, sends only read-only Python
probe via stdin, checks cgroup2 mount/options/current root, CPU/memory/PID
controller presence/enabled flags, systemd PID1, systemd-run and tmpfs/mount
presence; emits booleans only, no config/mount/cgroup change, no stage,
provider or native launch. Python compilation and PowerShell parser passed;
not run in restricted environment. Receipt is availability only, not
enforcement or delegation proof. If absent, HOLD; no new guest settings.
Then use small inert synthetic positive/negative tests: fixed finite CPU
quota with observed throttling, small memory cap with observed OOM/refusal,
small PID cap with observed refusal, tmpfs aggregate bytes and inode exhaustion
even with per-file limit respected, blocked outside writes, cgroup/relay/
tree absence and storage cleanup. Set exact test budgets before launch
and actual study limits later from pinned fixture/dependency inventory.
Do not run old suites without relevant delta.

S3/S5 BLOCKED, S6/S7 HOLD. No model, account/provider, native Codex, live turn,
smoke, pilot, reservation, credentials, billing/settings or main merge.

## E13 — Owner resource capability receipt (2026-12-17)

**ADOPT** the owner read-only observation; **REJECT** aggregate enforcement
qualification in the current guest under the unchanged no-parent-mutation
constraint. **HOLD** live/study. Exact E12 probe
`EGCA-Linux-Resource-Capabilities.ps1`; expected script hash in E12.
Owner output reports isolation precheck passed; cgroup2 root mount RW,
directory write access true, current group root true; CPU/memory/PID available
but all three subtree_enabled=false; PID1 not systemd despite systemd-run
binary presence; tmpfs and mount present; enforcement_tested=false,
provider_route_used=false, runnable=false. Wrapper exit 0, designated guest
terminate exit 0 and stopped_verified=true. Capability receipt, not a limit
test, and not independently repeated by agent.

Kernel [top-down constraint](https://docs.kernel.org/admin-guide/cgroup-v2.html#top-down-constraint):
child controller limits cannot be created without the corresponding parent
subtree controller enabled. The reported root has none enabled. Directory
writability does not establish delegation; systemd-run presence is not an
active service manager. Neither an extra child cgroup nor a namespace grants
the missing controllers. Per-process rlimits and a deadline are not aggregate
memory/PID/CPU limits. Do not enable the root controllers, change WSL
settings, start another guest or reduce the resource contract to get a pass.
A separately reviewed personal disposable Linux boundary with already
delegated CPU/memory/PID controllers is required for this route; actual
membership/readback, synthetic enforcement and teardown still required.
Tmpfs presence is not proof of mount permission, noswap, aggregate bytes/
inodes or containment of all writable paths. No new guest configuration.

Independent offline work: locally adapted the existing fake exchange to
request one full readback after a matching turn terminal; new journal phases
bind read intent/flush/reconciliation before telemetry_validated, exact final
synthetic journal sequence distinguishes history versus legacy test mode.
One existing fake server seam, no native path. Partial Windows output showed
all 13 new history scenarios completed as expected (3 positive, 10 refusal,
including stalled readback timeout), and 14 former study case receipts
before the process tool refused further result collection. The reviewer
reported outbound Visual Studio telemetry triggered by the runtime, contrary
to offline/no-company-network constraints; no claim of successful external
disclosure, and no retry/workaround. Full regression outcome unavailable,
so do not publish code as qualified. Existing E11/E12 published sources
unchanged; candidate requires isolated Linux full affected-path regression,
exact LF inventory, process/relay absence, stage cleanup and guest stop.
No provider/native activity was requested. No user or system settings
changed. S3/S5 BLOCKED, S6/S7 HOLD.

## E14 — Owner-run Linux history integration qualification (2026-12-17)

**ADOPT** exact E13 candidate synthetic history integration; **HOLD**
live/study. Owner ran prepared `EGCA-Linux-Study-History-Candidate.ps1`
against research base `65c987b72e27ab79fc2e4b30eee550b155955b28`. Host and guest verified 23/23
LF source hashes; isolation precheck passed. Re-extracted embedded bytes
without executing tests; all 23 hashes matched, map SHA-256
`fe3b9b90f123e7d39af7a755d6d151a5de18af9c9a7e68b9452d5cbd5473608d`, wrapper SHA-256 `01cd6a40f5690ab2f768e13892a66276ce229e1b775bb200b5684d6f3f853b78`.
Compared all 23 with published base via GitHub: 19 unchanged, four modified
(`phase_journal.py`, `rehearse_lifecycle.py`, `study_adapter.py`,
`test_study_adapter.py`). See [exact 23-file LF inventory](linux-study-history-file-hashes.json).
Base reference in wrapper was not a claim of previously published candidate.
This commit publishes only the exact tested code and scoped evidence.

| Observation | Owner receipt |
| --- | --- |
| Existing affected study cases | 26/26, 2 positive, 24 expected refusals |
| New integrated history cases | 13/13, 3 positive, 10 expected refusals |
| Combined | 39/39, 5 positive, 34 expected refusals |
| Positive history | response_first, event_first, not_loaded |
| Negative history | bad_start, missing_turn_ack, lost_reply, wrong_rpc, extra_turn, changed_item, trailing, stall, journal_intent, journal_ack |
| Watchdog | stdout_held, stall, history_stall timeout; other 36 did not |
| Independent process absence/relay | all 39 true |
| No replay/provider/live | all 39 no_replay=true, provider_route_used=false, runnable=false |
| check-linux | exit 0, stderr_bytes=0 |
| Focused regressions | 32/32, exit 0, zero failures/errors/skips |
| Guest | passed=true, stage_cleaned=true, wrapper exit 0, designated guest stopped |

The existing fake exchange sends one full history readback only after
matching acknowledged and correlated completed turn; requires fresh
non-ephemeral paginated fake startup; journal history_write_intent,
history_flushed, history_reconciled precede telemetry_validated. Exact
final synthetic journal sequences distinguish old versus history modes;
a matching intermediate receipt is not final success. Lost/mismatched or
trailing response, missing ack, journal failure and stalled readback
refuse, no resubmission. The fake store uses fixture data, not actual
native history persistence, so source-pinned native schemas, private
store isolation, tool and grader boundaries, and native fidelity remain
unqualified. No new provider/admission evidence. E13 Windows partial
failure/tool-review observation remains recorded; no host test retry.

Owner command: `& '<prepared-output-directory>/EGCA-Linux-Study-History-Candidate.ps1'`.
Inside disposable private stage, `/usr/bin/unshare --net /usr/bin/python3
<stage>/test_study_adapter.py check-all-linux` under 120s outer timeout;
32 focused tests: test_toy_dispatch; StudyTests.test_linux_boundary_and_inventory_fail_closed,
test_frame_bounds_and_startup, test_observation_refusals;
LimitsTests.test_expired_deadline_refuses_before_output_or_launch,
test_native_terminal_summary_cannot_substitute_full_inventory;
ToyTests.test_namespace_init_identity_and_reap,
test_linux_monitor_stderr_is_timeout_and_reap_bound;
test_study_history, test_toy_journal, test_lifecycle_recorder,
test_pending_lifecycle. Existing isolation/cleanup wrapper and source checks.
Unchanged runner and actual kernel overflow tests not repeated; E11 scoped
evidence remains. No parent mutation or WSL settings change. E13 aggregate
CPU/memory/PID delegation blocker and tmpfs enforcement gap unchanged.
S3/S5 BLOCKED, S6/S7 HOLD; no live authorization, native launch, account/
provider activity, smoke, pilot, replay, billing changes or merge.

## E15 — Dedicated personal Linux boundary plan (2026-12-17)

**ADAPT** infrastructure prospectively; **HOLD** execution. Owner approved
planning a separate dedicated personal Linux environment, not installation,
provisioning, host settings changes, download, guest start or live execution.
Base `64954be07ada5bcbf01562cd5992b706f28df576`, #21 open/unassigned with no intervening claim.
E13's WSL root controller blocker remains and E14 fake qualification remains
exact scoped. No change to historical guards, frozen proposal or D.

### Select the smallest existing personal host

Read-only Windows inventory (normal PowerShell without login profile):
registry EditionID Professional; Get-Command for Get-VM, New-VM,
VBoxManage.exe, vmrun.exe and qemu-system-x86_64.exe each unavailable in
restricted execution surface; C: free space approximately 24 GiB.
This is not proof that Hyper-V is disabled or that other storage/host is
unavailable; no privileged CIM, WSL, hypervisor, service, account or company
system access. [Microsoft Hyper-V requirements](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v)
identify optional feature and hardware requirements; enabling may require
administrative change/restart. Do not enable it. Do not install another
hypervisor or use Docker/Podman/company workspaces as an assumed independent
boundary. A second WSL distro is not evidence of separate resource
hierarchy and would not cure E13 absent additional host-level proof.

Prefer an already available personal Linux host with KVM/libvirt (or an
already installed equivalent VM manager). [Ubuntu libvirt docs](https://ubuntu.com/server/docs/how-to/virtualisation/libvirt/)
describe virtualization prerequisites and default network connectivity:
never use default NAT/bridge for this offline rehearsal. Existing personal
Linux desktop availability, permissions, architecture, free space and
memory are unobserved. Need a read-only owner inventory, not install.
Suggested owner command from personal Linux terminal (no sudo, service
start, network or settings change):

```bash
printf 'arch=%s\n' "$(uname -m)"
for x in qemu-system-x86_64 virsh virt-install; do
  if command -v "$x" >/dev/null 2>&1; then printf '%s=present\n' "$x"; else printf '%s=absent\n' "$x"; fi
done
if [ -r /dev/kvm ] && [ -w /dev/kvm ]; then echo kvm_access=yes; else echo kvm_access=no; fi
awk '/^MemAvailable:/ {printf "available_ram_mib=%d\n", $2/1024}' /proc/meminfo
df -Pk "$HOME" | awk 'NR==2 {printf "free_disk_gib=%d\n", $4/1048576}'
```

User can instead identify an existing personal VM with independently
delegated cgroups and verified no host shares or NIC; inventory required.
If no suitable personal host, stop before installation, purchase or
configuration. Windows fallback only if owner confirms already available
Hyper-V or equivalent plus a suitable volume; no reboot/enablement.
Proposed tiny **offline qualification only** VM allocation: 2 vCPU, 4 GiB
fixed RAM, 16 GiB disk, no swap, reserve at least 16 GiB remaining disk and
4 GiB available memory on host after allocation; candidate require >=32 GiB
free disk and >=8 GiB available RAM before allocation. These are planning
values, not measured workload needs, actual study caps or a purchase request.
If insufficient, stop; do not consume existing WSL/data space. Freeze actual
guest/image, hypervisor, versions and selected host before provision approval.
Official signed-image verification, exact SHA-256, release and package/
runtime inventory before any test; no invented installed pin. A minimal
supported systemd Linux image (candidate Ubuntu Server 24.04 LTS) with
cgroup v2, Python, util-linux and fixed inert test dependencies only, no
account credentials or native Codex. No download or acquisition now.

### Boundary design and smallest resource qualification

New guest with distinct virtual disk/kernel, no NIC (not even NAT/bridge),
no shared folders, host filesystem mapping, clipboard, guest-agent file
transfer, interop, secret, checkout or grader. Read-only virtual media of
only exact LF hash-verified test code; new private guest staging, no raw
private output. Console sanitized counts/digests/booleans only.
Verify VM device inventory independently from guest mount/link/network
readback, no host path or socket; fail closed. No native client or provider
needed. If provisioning requires network to install packages, separate
reviewed acquisition stage without personal credentials or study bytes,
disconnect before any test and pin all bytes; no package download inside
qualification. Clone only reviewed clean image if required; no cross-arm
store reuse or future provider route assumed. Shutdown and retain approved
evidence only; deletion separately scoped to verified new disposable stage.

Prefer guest-native systemd transient service for CPU/memory/PID resource
domain, not a second launcher or manual root controller toggles.
[systemd resource control](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html)
and [systemd-run](https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html)
document service-manager resource properties. Require active PID1,
cgroup v2 and controller readback: service manager owns parent, controller
outside test unit, unprivileged worker inside, no worker delegation or
writable cgroup/capabilities, actual membership before release, no escape.
If guest lacks available delegated controllers, refuse; do not modify
E13 guest or host subtree_control. New dedicated guest's normal service
manager may allocate its own child resource domains; no manual host/root
mutation. Reuse E11 watchdog, deadline, file limit, PID/network namespace
and existing receipt pattern; no independent process-launch framework.
Separate bounded tmpfs, private mount namespace and read-only base;
all controller/worker writable paths inventoried and bounded separately
from private receipts where necessary, no external writable escape,
no swap, finite byte/inode limits, no remount authority for worker.
Actual private storage and capability separation must be qualified later.

Predeclare small **inert** resource test budgets; final values only after
host/image review. Candidate per transient service: CPUQuota=25% period
100ms (cpu.max=25000 100000), MemoryMax=64 MiB, MemorySwapMax=0,
TasksMax=8, hard whole-process success cap 10s, bounded emergency cleanup
outside cap. Positive case below all limits; one separate finite CPU burst
and observe cpu.stat throttle increment (not cumulative CPU limit);
one bounded 96 MiB touched allocation inside 64 MiB service, require
memory.events evidence and refusal even if worker catches OOM;
at most 12 inert task creation attempts while others held briefly, require
pids.events max increment and refusal; verify pre/post exact unit/counter
identity and membership, no surviving descendants or relay. Counters
read before service removal, no lost counters treated as success.
Independently test capped tmpfs 64 KiB and 32 inodes in dedicated private
mount, positive below ceiling, fixed small file writes below per-file cap
and aggregate ENOSPC, separate empty-file inode exhaustion, no outside
writes, unmount and absent stage. Reject unsupported noswap or ambiguous
mount options rather than invent protection. These are proposed bounded
test cases, not proof: actual synthetic test implementation and owner
execution need review only after environment known. No full E14 or E11
rehearsal absent material shared code change. Future study values derived
from pinned task/image/dependency inventory and separately frozen; CPU
quota is bandwidth, memory.max may temporarily exceed, task controller
counts threads, no absolute kill instant or physical disk cap inferred.

S3/S5 BLOCKED, S6/S7 HOLD. No native/provider access, reservations, live
turn, historical replay, smoke/pilot, billing/auth or WSL changes, main
merge. Next obtain owner-selected personal host capability receipt and
review exact minimal provisioning step; continue source-only review
independently. No tool execution beyond read-only inventory or code change
in this evidence update.

## E16 — Windows storage and container alternative (2026-12-17)

**ADAPT** planning, not acceptance. Owner requested checking alternative
Windows volumes and Docker/WSL before using personal Linux desktop.
Base `1391cc09e4e45a1220c26983dacc57f1d7797e17`, issue #21 open/unassigned, no intervening owner.
Read-only PowerShell Get-PSDrive FileSystem and System.IO.DriveInfo:
three alternate local fixed NTFS volumes meet E15's prospective 32 GiB
disk floor; free space approximately 108.6, 49.0, 48.9 GiB.
C: approximately 24.5 GiB. Disk capacity alone does not establish RAM,
hypervisor, permission or workload suitability; no files moved or deleted.
Restricted Get-Command sees docker.exe and wsl.exe, not Hyper-V Get-VM/
New-VM or other tested hypervisor CLIs; Hyper-V management module manifest
and vmms service not visible. Docker Desktop/backend processes not visible;
Docker service not found. These are scoped observations, not proof of
absent installation or stopped remote engine. No Docker daemon/context
queried or started, no company system, credential, network or guest used.

Docker alternative: official [resource constraints](https://docs.docker.com/engine/containers/resource_constraints/),
[container create](https://docs.docker.com/reference/cli/docker/container/create/),
[none network](https://docs.docker.com/engine/network/drivers/none/),
[tmpfs](https://docs.docker.com/engine/storage/tmpfs/) document existing
CPU/memory/swap/PID, read-only filesystem and disconnected-network options.
Potentially simpler than VM for **inert aggregate resource tests**, because
Docker engine owns container cgroups. Confirm owner-selected personal-only
local Linux engine, no company workloads/credentials, actual controller
availability and image already locally present by pinned image digest;
read-only metadata check only after owner authorizes access/start if needed.
No daemon access from worker, no host shares, no socket, no privilege or
extra capabilities, no host PID/network namespace, no publish ports, no
restart, no external log driver, no image pull. Use fixed non-root worker,
read-only root, bounded tmpfs (including /dev/shm and all writable paths),
explicit no swap and finite byte/inode bounds, existing E11 watchdog.
Actual cgroup, mounts, network and process evidence plus adversarial denial
and independent teardown required; no merely configured flags count as
enforcement. Separate controller outside worker, ensure logs/events bounded;
do not make Docker a second study launcher. If image acquisition or engine
configuration needed, stop for distinct review. Docker shares its backend
kernel with other containers, including WSL backend where applicable; does
not by itself qualify E6 private authenticated runtime or grader isolation.
Dedicated disconnected VM remains preferred for stronger independent
boundary if Docker does not meet all acceptance criteria. No assumption
that Docker Desktop daemon/backend itself cannot egress or that container
network none proves host-wide no telemetry. Do not start on ambiguous
personal/company engine or weaken offline requirements.

[Microsoft WSL architecture](https://learn.microsoft.com/windows/wsl/about)
describes shared WSL2 kernel/resource VM and distro namespaces. Another
WSL distro, or moving a VHD to another drive, does not itself supply missing
child controllers. E13 existing guest remains untouched, no WSL config
or controller enablement. [Docker Desktop WSL backend](https://docs.docker.com/desktop/features/wsl/)
and [settings](https://docs.docker.com/desktop/settings-and-maintenance/settings/)
clarify backend/VM resource differences; do not relocate existing engine
storage or change global limits just to obtain a pass.
Decision: Windows storage now sufficient for planning; investigate existing
personal-only Docker engine as optional narrow fake resource route before
separate VM or Linux desktop. Owner confirmation of personal engine and
specific read-only check needed; no workload start/pull or settings change.
No execution test, no source change, no repeated E14. S3/S5 BLOCKED,
S6/S7 HOLD; no live activity, provider/account access, smoke/pilot, replay,
new reservation or main merge.

## E17 — Owner Docker capability receipt (2026-12-17)

**ADAPT** narrow container candidate; **HOLD** enforcement and live/study.
Base `97ad36f5122f4178a7a799b5a0387e3bbc9e6b7b`, #21 open with no intervening claim. Owner confirmed Docker Desktop is exclusively personal and reported engine running. Restricted agent read-only query of explicitly local `desktop-linux` named pipe returned permission denied (exit 1); no elevation or alternate daemon attempted. Owner then ran:

```powershell
docker --context desktop-linux info --format 'OS={{.OSType}} CgroupVersion={{.CgroupVersion}} CgroupDriver={{.CgroupDriver}} CPUs={{.NCPU}} MemoryBytes={{.MemTotal}} Kernel={{.KernelVersion}}'
docker --context desktop-linux image ls --format '{{.Repository}}:{{.Tag}} {{.ID}} {{.Size}}' | Where-Object { $_ -match '^(python|ubuntu|debian|alpine|busybox):' }
Get-CimInstance Win32_OperatingSystem | Select-Object @{N='AvailableRAM_GiB';E={[math]::Round($_.FreePhysicalMemory/1MB,2)}}
```

Owner receipt: OS linux, cgroup version 2, cgroupfs driver, 8 CPUs,
12542664704 bytes (~11.68 GiB) backend memory, WSL2 kernel
`6.18.33.2-microsoft-standard-WSL2`. Filtered local base image inventory
empty (not evidence that no images of any kind exist). Available Windows
RAM 5.86 GiB at observation; prompt reported 81% CPU, a contextual snapshot
not a load test. Backend total memory is not free host memory; E15 8 GiB
new-VM planning threshold not met at that instant. Narrow E15 inert 64 MiB
container is a different prospective workload; require fresh host headroom
and avoid contention before any test, not a waiver of VM planning reserve.
Cgroup metadata is not controller delegation, membership, readback or
actual enforcement. Docker WSL backend does not independently qualify a VM,
native runtime or grader boundary. E13 guest untouched.

Next decision: no known suitable clean local image. Do not repurpose an
unknown personal application image. Seek distinct approval for acquisition
of one small official Linux Python image (exact platform, digest and
provenance to be reviewed before acquisition), no study files or credentials
in acquisition; no image pull inside offline qualification. If unavailable
or disallowed, use the dedicated personal Linux host inventory path. No
container start, pull, settings change, test, additional resource claim,
source changes or provider activity in this step. Prior qualified test
results unchanged. S3/S5 BLOCKED, S6/S7 HOLD.

## E18 — Pinned image acquisition and resource candidate (2026-12-17)

**ADOPT** acquired image pin for the narrow inert candidate; **HOLD**
resource enforcement and live/study. Base `04e8acfaff4ba5b10584575594ede773f7efbf1b`, #21 open with no
intervening claim. Owner explicitly approved one official Python image only.
[Docker official Python tags](https://hub.docker.com/_/python/tags?name=3.13-slim-trixie)
listed amd64 manifest prefix matching receipt. [Docker digest pull](https://docs.docker.com/reference/cli/docker/image/pull/)
and [official-image source](https://github.com/docker-library/official-images/blob/master/library/python)
reviewed; digest identity, not signature verification or general image trust.
Owner first ran manifest resolution and attempted pull; failed invalid
reference before download. Root cause reproduced locally using inert string
fixture: PowerShell automatic `$Matches` overwrote case-insensitive
`$matches` with a Hashtable during regex match, producing
`docker.io/library/python@`. Renamed platform array, validated digest and
used explicit braced interpolation. Owner then resolved official
`python:3.13-slim-trixie` linux/amd64 manifest and pulled by digest:

```powershell
docker --context desktop-linux manifest inspect docker.io/library/python:3.13-slim-trixie
docker --context desktop-linux pull --platform linux/amd64 docker.io/library/python@sha256:e123d49d13f666b842ae2b925bf30703910481c67c89edc0a6b42e09d2b2168d
docker --context desktop-linux image inspect docker.io/library/python@sha256:e123d49d13f666b842ae2b925bf30703910481c67c89edc0a6b42e09d2b2168d --format 'ID={{.Id}} OS={{.Os}} Architecture={{.Architecture}} Size={{.Size}} RepoDigests={{json .RepoDigests}}'
```

Four layers reported Pull complete; reported pull digest and RepoDigests
match full platform digest, local image ID reported same SHA-256, OS linux,
architecture amd64, size 176143134 bytes. This is the reported local image
identity, not a separately verified config-digest or signed-provenance claim.
No image execution, no study bytes sent, no settings, provider, or account
changes. Image acquisition intentionally online and separate from tests.

Prepared owner-run `EGCA-Docker-Resource-Rehearsal.ps1`, wrapper SHA-256
`7710692baccc5d7d5a48cd5591d31e1b81476004763c5aa85494e234fef863ae`. PowerShell AST syntax check zero errors; no local Python
execution or Docker test from restricted agent. Candidate uses exact local
image and `--pull never`, explicit personal named pipe context, fresh host
RAM >=5 GiB and CPU <80% (prospective conservative narrow-test checks, not
E15 VM thresholds). Six disposable uniquely labelled containers: under,
cpu throttle, OOM child, task exhaustion, tmpfs byte and inode exhaustion.
CPU 25%/100ms, memory 64 MiB/no swap, 8 tasks; exact engine and in-container
cgroup membership/limits, non-root, no effective capabilities, no new
privileges, read-only root/cgroup, loopback-only, no added host mounts,
no daemon socket; bounded 64 KiB shm, no persisted log driver. For scratch
cases require 64 KiB/32 inodes and actual noswap/nosuid/nodev/noexec flags;
unknown unsupported options refuse, never weaken to pass. Ten-second
whole-case success cutoff including cleanup, bounded emergency CLI
containment outside it; host starts only exact inert candidate containers,
no study launcher or provider. Inspect exit and remove only same unique
label/name/ID; require no remaining container with label. This is daemon
inventory, not independent host PID proof; Docker backend egress, generic
writable mounts, complete output capture enforcement, private native/grader
isolation remain unqualified. No claim of hard bounded host capture from
trusted inert short receipts; E11 actual study watchdog remains unchanged.
Do not treat candidate or parser success as kernel enforcement. No E14 or
E11 rerun. S3/S5 BLOCKED, S6/S7 HOLD. Owner-run results pending.

## E19 — Owner Docker aggregate resource receipt (2026-12-17)

**ADOPT** scoped inert aggregate CPU/memory/PID enforcement on exact
E18 Docker boundary; **ADAPT** storage diagnosis; **HOLD** full qualification
and live/study. Base `b9d2bd4399e6fd163667f295c66d7bcf5ff44781`, #21 open with no intervening claim.
Owner ran `EGCA-Docker-Resource-Rehearsal.ps1`; rehashed local wrapper after
receipt SHA-256 `7710692baccc5d7d5a48cd5591d31e1b81476004763c5aa85494e234fef863ae`
matching E18. Exact image SHA-256
`e123d49d13f666b842ae2b925bf30703910481c67c89edc0a6b42e09d2b2168d`;
precheck passed at 7.35 GiB available host RAM, 31% CPU. This does not
meet E15's separate 8 GiB new-VM threshold or prove persistent headroom.

| Case | Elapsed ms | Result / receipt |
| --- | ---: | --- |
| under | 2395 | pass; positive |
| CPU | 3688 | pass; nr_throttled delta 15 |
| memory | 2360 | pass; OOM-kill delta 1, child refused |
| pids | 1930 | pass; max delta 1, seven children reaped |
| tmpfs bytes | 1258 | refusal; container_exit_mismatch, receipt null |
| tmpfs inodes | 1286 | refusal; container_exit_mismatch, receipt null |

All six report container_absent=true via labelled daemon inventory;
all available case/precheck receipts provider_route_used=false, runnable=false.
Summary 4 passed / 2 failed, qualified=false (wrapper specifies exit 1;
owner did not separately print shell exit code). Exact cgroup readback,
non-root/privilege checks, network/mount checks and 10s success bound
passed in four cases. CPU bandwidth throttle, not cumulative CPU cap;
PID task count includes worker; OOM event observed. No host-independent
process inventory, all-writable-path/storage or daemon egress claim.
Tmpfs startup/exit-state mismatch precedes receipt parsing, so cannot
infer cause, whether worker started, actual flags or bytes/inodes enforcement.
Neither failed case counts as a storage pass. Kernel [tmpfs docs](https://docs.kernel.org/next/filesystems/tmpfs.html)
confirm noswap and inode limits are distinct mount options; that does not
prove support through this Docker runtime.

Prepared `EGCA-Docker-Tmpfs-Diagnostic.ps1`, derived from exact E18
wrapper with same image, flags, code, prechecks, deadlines and labelled cleanup;
only selects tmpfs cases, stops after first refusal, emits sanitized CLI exit,
container exit/state, started/PID/OOM booleans, output/error byte counts and
allowlisted error categories before original mismatch assertion. No raw
stderr or state error. SHA-256
`c2ed50821c2963ae89b38270a9c56db59eccd2e2ad781a7dba6e297a64d7a09f`;
PowerShell AST zero errors, not executed by agent. If runtime rejects
noswap or other required flag, do not remove it to pass; revisit separate
boundary or review equivalent enforceable contract independently. No four
passing case replay, Linux history replay, source guard or WSL settings
change. S3/S5 BLOCKED, S6/S7 HOLD, provider admission unobservable.

## E20 — Tmpfs diagnostic and boundary decision (2026-12-17)

**REJECT** current Docker route as complete study boundary; retain E19 scoped
aggregate evidence; **ADAPT** to independent personal VM/host plan E15;
**HOLD** live/study. Base `3597cb4143956ff35efc9cb5287f21ebb3b844d0`, #21 open with no intervening claim.
Owner ran prepared `EGCA-Docker-Tmpfs-Diagnostic.ps1` (E19 wrapper SHA-256
`c2ed50821c2963ae89b38270a9c56db59eccd2e2ad781a7dba6e297a64d7a09f`).
First invocation refused host_ram_below_5_gib before container creation;
separate RAM snapshot 5.01 GiB. Later precheck passed at 10.42 GiB host RAM,
12% CPU, same pinned E18 image. tmpfs_bytes startup probe: daemon status
created, PID zero, state exit 128, CLI exit 1, started=true (unreliable,
see below), OOM false, stdout zero, state error 29 bytes and stderr 58 bytes,
both categories other. Exit mismatch, receipt null, elapsed 1247 ms,
container_absent=true. Diagnostic stopped after first refusal, 0 pass / 1
fail, tmpfs_qualified=false; inode case not repeated. No provider route or
runnable result. No installed-engine raw error retained.

Source review: pinned upstream Moby [merge admission](https://github.com/moby/moby/blob/59a515842645d7546279d05acf8351d84f21d56d/vendor/github.com/moby/sys/mount/flags_unix.go#L49-L104)
allows nr_inodes and a limited flag/key set, not noswap; [OCI mount path](https://github.com/moby/moby/blob/59a515842645d7546279d05acf8351d84f21d56d/daemon/oci_linux.go#L492)
calls the merge. Reproduced local inert string lengths for the upstream
invalid-option format with noswap: state error 29 UTF-8 bytes; standard
Docker error prefix + newline 58 bytes, exactly matching owner. Strong
source-and-receipt-consistent explanation, not proof of exact engine build
or raw error. No need to repeat startup merely to strengthen a diagnostic
when complete boundary already blocked. Independently reproduced diagnostic
bug: ConvertFrom-Json converts zero ISO timestamp to DateTime; cast to
string gives 01/01/0001 00:00:00 and string prefix test incorrectly reports
started=true. Do not rely on that field to claim worker started or did not
start. State created, PID zero, no stdout/receipt and exit mismatch suffice
for fail-closed decision. Original wrappers/hashes preserved. No claim
of actual mount flags or storage enforcement, no removal of noswap and no
privileged mount workaround.

Next: already available dedicated personal VM manager on Windows (E16
alternate volume disk headroom, latest RAM meets E15 8 GiB planning floor
at instant only) or dedicated Linux desktop/KVM. Owner read-only inventory
if available, no enable/install/start/service/setting changes: Windows
Get-Command Get-VM,New-VM,Get-VMHost, Get-Service vmms, optionally Get-VMHost
read-only if cmdlet/service available; Linux E15 exact inventory (no sudo).
Then pre-reviewed disconnected guest with independently managed cgroup v2
and bounded tmpfs; reuse existing E11/E14 evidence, no whole-suite repeat.
Docker remains narrow historical evidence, not qualified native/worker/grader
or independent host boundary. No historical guard changes, no provider,
account, smoke, pilot or main merge. S3/S5 BLOCKED, S6/S7 HOLD.

## E21 — Owner Windows virtualization inventory (2026-12-17)

**ADAPT** host selection; **HOLD** provisioning and live/study. Base
`dfe963751c048b0684eb5b58c32a6eee4b9963e3`, #21 open with no intervening claim. Owner normal PowerShell
read-only inventory returned no rows for either:

```powershell
Get-Command Get-VM, New-VM, Get-VMHost -ErrorAction SilentlyContinue | Select-Object Name, Source
Get-Service vmms -ErrorAction SilentlyContinue | Select-Object Name, Status
```

This corroborates restricted agent E15/E16 observations and establishes no
affirmative availability of an already operational Hyper-V management path;
not proof of disabled optional feature, absent hardware virtualization or
all possible hypervisors. No administrative cmdlet, service start, feature
enablement, download, installation, disk move or settings change. E16 storage
and E20 point-in-time RAM are not sufficient to qualify a VM boundary.
Choose existing personal Linux desktop as next candidate; run exact E15
read-only owner inventory (architecture, QEMU/libvirt CLIs, KVM access,
MemAvailable, free home filesystem). No sudo, service starts, installation,
network or guest launch. Stop before provisioning until exact available
boundary, image/pins, isolation and resource test plan approved. Prior E19
narrow Docker aggregate evidence remains; no repeat of Docker tmpfs or E14
qualified rehearsal. S3/S5 BLOCKED, S6/S7 HOLD. No live/client/provider,
account, replay, smoke/pilot, settings or main changes.

## E22 — Personal-only boundary and hosted alternatives (2026-12-17)

**REJECT** work Linux desktop and work Coder; **ADAPT** personal boundary
planning; **HOLD** provisioning/live. Base `e2be5eed400f103cc3494f14f381d1da8ce43efe`, #21 open with no
intervening claim. Owner clarified only Linux desktop is a work device and
will not use it; no work resources, networks, credentials or account access.
Owner asked about GitHub Codespaces and Coder. Documentation-only review:

- [Codespaces security](https://docs.github.com/en/codespaces/reference/security-in-github-codespaces): separate VM and virtual network per codespace,
  outbound internet allowed, GitHub token automatically scoped to repository
  permissions, authenticated tunnels; authorized secrets can be injected.
  Default codespace is not E15's no-NIC, no-credentials independent guest.
  Nested inert qualification might be possible with separately verified
  isolation, but existing E19/E14 evidence makes another generic fake run
  low value. [Codespaces billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)
  meters compute/storage against quotas or billing. No quota/account access,
  spending authorization or codespace creation. GitHub-hosted Actions
  likewise not selected as substitute for independent disconnected runtime.
- [Coder documentation](https://coder.com/docs): Terraform-backed workspace
  provisioning targets existing Docker/Kubernetes/VM/cloud infrastructure;
  security and resource enforcement depend on exact underlying workload
  boundary and deployment configuration. Self-hosted Coder is a possible
  future orchestration layer, not a substitute for a qualified guest. Docker
  template on the same unqualified Docker boundary does not fix E20.
  VM-backed Coder would require the same VM qualification plus control-plane,
  workspace agent and credential/network review. Do not use work Coder or
  introduce a Coder deployment merely for a single bounded study. No new
  cloud provider, SaaS account, model, resources or cost authorized.
- [Microsoft Hyper-V installation requirements](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v):
  Hyper-V is an optional feature on supported Windows Pro/Enterprise editions,
  requires suitable hardware and administrative enablement; restart may be
  required. E15 registry reported Professional, E21 management commands and
  service not visible; feature state unverified. Prefer owner read-only
  administrator inventory `Get-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V-All | Select-Object FeatureName,State`.
  This is a state query, not enablement. If available but disabled, present
  exact impact/rollback and request distinct owner approval before any host
  feature change or reboot; independently review coexistence with WSL/Docker,
  personal workloads, fresh E15 disk/RAM floor and disconnected VM plan.

Do not equate common cloud VM isolation with verified offline test boundary.
A separately authorized personal cloud VM could be evaluated if local path
fails, with independently enforced no egress/credential leakage and explicit
cost cap, but no procurement or provisioning now. Existing E13/E14/E19/E20
observations and negatives preserved. No host feature changes, downloads,
new services, guests, live/client/provider access, reservations, smoke/pilot,
billing/settings or main changes. S3/S5 BLOCKED, S6/S7 HOLD.

## E23 — Reusable personal workspace architecture candidate (2026-12-17)

**ADAPT** prospective design based on expected recurring research workloads;
**HOLD** provisioning and live/study. Base `2d8f38fe18a63c90b1d02f10e314cdc899b51e38`, #21 open with no
intervening claim. Owner expects reuse beyond a single study, so E22's
preference for only a direct VM is not a blanket rejection of orchestration.
No employer architecture, repositories, credentials, hosts or code accessed
or incorporated. Public documentation reviewed only:
[Coder templates](https://coder.com/docs/templates),
[Firecracker prerequisites and production boundary](https://github.com/firecracker-microvm/firecracker/blob/main/docs/getting-started.md),
[Google Compute Engine nested virtualization](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/overview).
Coder can manage repeatable Terraform workspace provisioning, Firecracker
requires Linux KVM and a reviewed host/jailer configuration, and Google
Compute Engine supports nested virtualization for eligible configurations.
Exact installed versions, eligibility, location, account/project, permissions,
network/control plane, cost, and host/kernel/images remain unverified.

Prospective smallest architecture to review, not runnable or authorized:
1. Personal-only provisioner/control plane outside experiment worker and
   grader. Coder workspace template, if chosen, provisions/deprovisions a
   pinned personal VM/host and carries no study secrets into worker. No
   work Coder or employer template reuse. Do not add a second study launcher.
2. Start with one fresh independent Linux guest; direct dedicated VM may
   suffice. If recurring creation/teardown and disconnected network demand
   justify it, a compatible KVM host (local or personal cloud) can launch a
   pinned Firecracker microVM with no NIC for offline probes. Qualify exact
   host/jailer/kernel/rootfs, no host mount or API/metadata/credential leak,
   delegated CPU/memory/PID cgroups, noswap and bounded tmpfs, actual readback,
   deadline and teardown. Nested VM support alone is not proof of any of this.
3. Reuse the existing study adapter/controller/watchdog and evidence ledger;
   Coder only manages infrastructure lifecycle. One worker per fresh arm,
   separately isolated grader receives only allowlisted final product.
   No model execution in infrastructure qualification; future native route
   remains distinct, narrowly bound, independently and separately authorized.
4. Review one pinned infrastructure vertical slice and a bounded teardown/
   cleanup receipt before deciding whether automation repetition merits
   a reusable template. No broad runner fleet, cluster or parallel arms;
   no acquisition, cloud resource creation, account access, cost, secret,
   role or network change without separate explicit review and approval.
   Personal Windows Hyper-V status check remains a lower-complexity fallback.

Existing E14/E19 scoped outcomes preserved; no repeated fake suite simply
because orchestration platform changes, but any changed material boundary
requires affected containment proof. No cloud or Coder provisioning or
implementation performed, no company access, no live/native/provider turns,
smoke/pilot or merge. S3/S5 BLOCKED, S6/S7 HOLD.

## E24 — Personal workspace vertical slice acceptance contract (2026-12-17)

**ADAPT** prospective reusable personal infrastructure; **HOLD** provisioning
and study. Base `d736e7371103bf7186305b2f030e76324e29d31a`, #21 open with no intervening claim. No
external deployment receipt is credited to EGCA, and no external repository
contents, organization-specific implementation, identifiers, policies,
credentials, config, artifacts or code are incorporated. Contract below
extends E15/E19/E20/E23 using existing EGCA lifecycle, no-replay and
resource boundaries and public platform documentation referenced there.

| Step | Minimal observation before advancing |
| --- | --- |
| 0 Personal host | Owner-selected personal local/remote host; actual KVM or hypervisor eligibility and delegated resources, pinned image/artifact provenance, fresh headroom, separate explicit acquisition/provisioning decision. Cloud requires independently reviewed cost cap/teardown and no work account. |
| 1 Inert guest lifecycle | One disposable guest, immutable verified kernel/root/image and separate fresh scratch, no guest NIC, host-share, provider, credential or grader; inert finite init/boot serial metadata only. Trusted outer supervisor owns exact guest identity, whole-domain deadline and process membership. |
| 2 Abnormal teardown | Terminate the supervising domain leader in a controlled synthetic case; outer observer checks guest process/descendants absent, service cgroup/runtime IPC gone, exact reservation retired and duplicate launch refused; no second guest launch for ambiguous result. Bounded emergency cleanup and private sanitized receipt, no native client. |
| 3 Resource delta | Actual CPU/memory/PID cgroup membership/readback/denial at chosen boundary and byte/inode/noswap tmpfs enforcement; no extra privilege or host writes; reuse qualified prior source and test only materially changed environment aspects. A daemon-reported removal or configuration flag alone does not pass. |
| 4 Optional orchestration | Only after 1–3: one Coder template version, pinned personal provisioner, deterministic inputs, lifecycle create/stop/destroy and idempotent rejection of duplicate/retired build; no cross-guest home, token, grader or privileged socket. Provisioner/agent authority separate from guest. If direct VM suffices, defer Coder until repetition justifies. |
| 5 Study integration | Keep existing adapter/controller/watchdog and separate grader; delta review exact runtime/image/tool policy/context on chosen environment. Native telemetry, account route/headroom and live approval remain separate gates. Offline lifecycle success cannot prove provider admission or qualify prior attempts. |

One vertical slice, no cluster, fleet, parallel runs or redundant launcher.
Choose personal local dedicated VM (read-only Hyper-V status still possible)
or explicitly authorized personal cloud KVM candidate (e.g. supported GCE
nested virtualization) before implementation. Pricing, exact host type,
regional availability, isolation and credential handling not verified.
No personal cloud account access, compute/VM creation, billing, acquisition,
installation, network settings, native/model/provider activity, smoke/pilot
or main merge. S3/S5 BLOCKED, S6/S7 HOLD. No employer material reused.

## E25 — Personal GCE cost and provisioning plan (2026-12-17)

**ADAPT** cost-conscious personal cloud candidate; **HOLD** account access,
provisioning and study. Base `7df24ee252bca39e5446d3bb1efabc2d9907a5c3`, #21 open with no intervening claim.
Public documentation only, not a live quote/account check. [GCE nested
virtualization](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/overview)
supports eligible Linux VM configurations; E2 is excluded, so free-tier
E2 micro is not a Firecracker host. N2 Intel candidates need exact zone,
platform, nested-virtualization enablement, quota and KVM verification.
[General-purpose VM public rates](https://cloud.google.com/products/compute/pricing/general-purpose?hl=en),
[disk rates](https://cloud.google.com/compute/disks-image-pricing),
[external IP rates](https://cloud.google.com/vpc/network-pricing),
[free tier](https://docs.cloud.google.com/free/docs/free-cloud-features?hl=en)
reviewed. US reference/default Iowa on-demand illustrative USD, no discounts,
tax, trial credit or free quota assumed; verify exact chosen region
(e.g. Iowa or South Carolina) and quote before creation. Rates can change.

| Resource | Reference cost |
| --- | ---: |
| N2 standard-2, 2 vCPU/8 GiB | $0.097118/hour |
| N2 standard-4, 4 vCPU/16 GiB | $0.194236/hour |
| E2 standard-2, 2 vCPU/8 GiB, not nested-capable | $0.06701142/hour |
| Balanced zonal PD 50 GiB | ~$5/month ($0.000136986/GiB-hour) |
| Standard zonal PD 50 GiB | ~$2/month, ignore potential free tier |
| External IPv4 on running standard VM | $0.005/hour (avoid persistent allocation) |

Illustrative compute + 50 GiB balanced disk retained full 730-hour month,
no IP/egress/logging/snapshots/managed services or tax:

| Active hours/month | N2 standard-2 | N2 standard-4 |
| ---: | ---: | ---: |
| 20 | $6.94 | $8.88 |
| 40 | $8.88 | $12.77 |
| 80 | $12.77 | $20.54 |
| 730 (always on) | $75.90 | $146.79 |

First candidate N2-standard-4 for host headroom, one 4-hour absolute
lifetime, one 50 GiB balanced boot disk, free Linux distro, no accelerators.
4h compute $0.776944 + disk 50*4*0.000136986=$0.0273972 + worst-case
4h public IP $0.02 = ~$0.82 baseline if disk deleted at end; N2-standard-2
~$0.44 but less host headroom, no smaller actual study cap assumed.
Propose $5 initial planning allowance for incidentals, no charge guarantee
or approval. No sustained discount, Spot, commitment or trial credit
assumed. Separate always-on Coder E2-standard-2 + 20 GiB balanced disk
~$50.92/month before IP, worker and other fees; E2 is control plane only.
[Coder evaluation sizing](https://coder.com/docs/install/server/requirements)
2 cores/4 GiB, local PostgreSQL option for evaluation. Community software
license itself no incremental fee; no external managed DB or public load
balancer selected. Defer Coder until guest passes; later single on-demand
host might co-locate control plane outside isolated worker after review.

Cost containment: [GCE absolute VM runtime termination](https://docs.cloud.google.com/compute/docs/instances/limit-vm-runtime)
choose delete at fixed time, boot disk auto-delete verified; not a spending
cap; inspect absence of VM, disk, static IP, snapshot, NAT, logs/other paid
resources after run through personal external control plane. Stopping VM
still charges persistent storage/static IP where retained. [Budget alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets)
not automatic hard cost cap; require explicit separate owner-approved priced
manifest, exact resource inventory, lifetime, no auto-restart, independent
cleanup and account isolation. Do not enable billing or change settings now.

Network proposal: [IAP TCP forwarding](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding)
for owner management of outer host without public ingress/IP where feasible;
separately reviewed artifact acquisition route disabled for test, no bound
service account or personal/work credentials in guest, no cloud metadata or
NIC in inner inert guest. Outer host control-plane connection is not airgap;
verify microVM no NIC/no shares independently and deny guest access to
control plane/metadata. Logs/storage costs and cloud-specific controls need
separate review. E24 one guest lifecycle/teardown then resource delta,
no native/provider turns or Coder fleet. Exact project, pricing, zone,
VM/image/kernel/Firecracker pins, private teardown and owner authorization
still missing. No account access, procurement, billing change, provisioning,
model or company infrastructure, smoke/pilot, live, replay or merge. S3/S5
BLOCKED, S6/S7 HOLD.

## E26 — Direct E2 VM alternative to nested Firecracker (2026-12-17)

**ADAPT** prospective design toward smaller direct VM; **HOLD** equivalence,
provisioning and study. Base `008bdbcaba7650ba3011773ad7a364c1e77f8a2a`, #21 open with no intervening claim.
Owner asked what E2 can host and whether Firecracker is necessary; reviewed
[general-purpose E2 machines](https://docs.cloud.google.com/compute/docs/general-purpose-machines),
[public shared-core and standard rates](https://cloud.google.com/products/compute/pricing/general-purpose),
[systemd resource control](https://www.freedesktop.org/software/systemd/man/249/systemd.resource-control.html),
[systemd private network](https://freedesktop.org/software/systemd/man/latest/systemd.exec.html),
[GCE default NIC](https://docs.cloud.google.com/compute/docs/instances/create-instance-multiple-nics),
[VPC firewall metadata exceptions](https://docs.cloud.google.com/firewall/docs/firewalls)
and [GCE instance no-service-account options](https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/create).
E2 can run a normal Linux VM with systemd, Python, build tooling, Coder or
Docker; no nested virtualization, GPU or local SSD; shared-core types are
not two dedicated cores. Firecracker is not needed to obtain an independent
guest kernel if each study worker has its own disposable cloud VM.

Illustrative standard public USD compute rates, same E25 assumptions;
50 GiB balanced disk $5 per full month if retained; no discounts/credits
or unmodeled fees assumed:

| Machine | vCPU / GiB | USD/hour | 40 active hours + retained disk | 80 active hours + retained disk |
| --- | --- | ---: | ---: | ---: |
| E2 micro (shared) | 2 / 1 | 0.008376428 | 5.34 | 5.67 |
| E2 small (shared) | 2 / 2 | 0.016752855 | 5.67 | 6.34 |
| E2 medium (shared) | 2 / 4 | 0.03350571 | 6.34 | 7.68 |
| E2 standard-2 | 2 / 8 | 0.06701142 | 7.68 | 10.36 |
| N2 standard-4 (E25) | 4 / 16 | 0.194236 | 12.77 | 20.54 |

Prefer E2-standard-2 as first *inert qualification* VM candidate because of
headroom, not established study sizing. Four-hour disposable baseline
$0.26804568 compute + $0.0273972 disk + up to $0.02 IP = ~$0.32 before
other charges, assuming verified deletion. E25 proposed $5 planning
allowance unchanged, not hard cap or approval. Eligible free E2 micro
could host small utilities, not presumed adequate qualification capacity.
No account access or free-credit reliance. No always-on Coder initially.

Prospective equivalence review (not a change to frozen guards): one dedicated
fresh E2 Linux VM per worker; distinct independent grader VM for future
untrusted product. Trusted systemd service manager and observer outside
unprivileged worker; use existing watchdog, private mount namespace, bounded
noswap tmpfs mounted by trusted controller (no Docker tmpfs parser), cgroup
v2 CPUQuota/MemoryMax/MemorySwapMax/TasksMax, membership, actual counter
readback, denial and independent whole-domain cleanup. Kernel supports
noswap only if actual pinned image/kernel/mount qualifies; no setting
privilege for worker. No host/share checkout/credential/grader mounts,
no writable external paths; allowlisted artifacts only. Reuse the existing
controller rather than a new launcher.

Unlike E15 no-NIC guest, GCE outer VM normally has a NIC and VPC firewall
rules cannot deny metadata server traffic; removing external public IP
alone is insufficient. No attached service account or secret metadata;
no trusted credential mounted in worker. Explicit default-deny VPC and
separate acquisition, private worker network namespace loopback only,
no capabilities/setns or inherited sockets, deny metadata IPv4/IPv6 and
host-control interfaces; independently observe actual absence of routes,
interfaces, access and FD leakage. Outer control plane/management retains
separate trust, so do not claim whole VM disconnected. If threat model
requires no NIC on entire worker guest or independent guest kernel from
trusted in-VM supervisor/receipt, stop and retain N2/Firecracker no-NIC
microVM path. Do not waive E15/E24 acceptance or relax historical live
guards. This is a prospective design to review for equivalent functional
isolation, not a pass or authorization. Coder optionally provisions one
E2 per fresh workspace later, only after actual guest/worker/teardown
qualification; no Firecracker/nested host unless evidence requires it.

Next select direct E2 or N2 fallback after owner review; exact pinned
personal project/region/quote/images, isolation, independent evidence and
bounded cost/provisioning approval pending. No cloud account access,
resources, costs, billing, settings, native/client/model/provider access,
replay, smoke/pilot or merge. S3/S5 BLOCKED, S6/S7 HOLD. E14/E19 scoped
qualified results and E20 tmpfs failure preserved; only changed boundary delta.

## E27 — Provider-neutral compute alternatives and Coder scope (2026-12-17)

**ADAPT** prospective provider selection only; **DEFER** Coder as optional
orchestration, **HOLD** equivalence/provisioning/live. Base `5d668d4e5b99430920135818d2d73528baee7be5`,
#21 open with no intervening claim. Owner requested additional compute
options and asked whether Coder compatibility is needed. Existing study
controller/launcher, recorder, watchdog, immutable evidence and independent
grade boundary do not depend on Coder. E24 optional orchestration step is
not a study gate; no new Coder requirement or removal of a safeguard.
A tested repeatable VM creation/destruction path suffices prospectively;
choose provider-neutral manifest and only introduce workspace manager or
Terraform when actual recurring lifecycle work justifies it.

Public price/capability review, illustrative USD, no account access, quote,
credit, taxes, region eligibility or provisioning. For comparisons use a
fresh Linux VM around 8 GiB; public monthly caps are not always-on study
needs. 40 active hours billed with deletion (not merely stop) where required;
retaining disk/images, IPv4, egress, logs or snapshots can add cost.

| Candidate | Reference offer | Approximate 40h cost / monthly cap or equivalent | Scope |
| --- | --- | --- | --- |
| GCE E2 standard-2 | 2 vCPU,8 GiB,50 GiB balanced PD | $2.68 compute + ~$0.27 disk time = ~$2.95 if deleted; $7.68 with disk retained month | E26 candidate, native VM expiry/delete, metadata/worker network qualification required |
| DigitalOcean Basic | 4 shared vCPU,8 GiB,160 GiB SSD | $0.07143/h => $2.86 / $48 | [Pricing](https://www.digitalocean.com/pricing/droplets); [metadata](https://docs.digitalocean.com/products/droplets/how-to/access-metadata/) exists even private Droplets; exact lifecycle expiry and isolation unverified |
| AWS Lightsail Linux IPv4 | 2 vCPU,8 GB,160 GB disk | ~$2.41 estimated 40h using $44/730h; $44 cap | [Bundles](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-bundles.html), [billing](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-frequently-asked-questions-faq-billing-and-account-management.html): charged until deleted; IPv6-only $40 may need access review |
| Vultr Cloud Compute | 4 vCPU,8 GB | ~$2.19 estimated 40h from $40/730h; $40 cap | [Public reference](https://agent.vultr.com/); [stopped billing](https://docs.vultr.com/support/platform/billing/are-stopped-instances-still-billed-on-vultr); exact zone/hourly quote needed |
| Hetzner CPX31 US | 4 shared vCPU,8 GB | $0.1178/h => $4.71 / $73.49 excl IPv4/tax | [2026 price change](https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/), [billing](https://docs.hetzner.com/cloud/billing/faq/); no longer assume old US price, delete to stop |
| OCI Always Free A1 | Arm, up to 2 OCPU/12 GB equivalent on current official page | eligible $0 within limits | [Free resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm); home capacity and idle reclaim, ARM cannot substitute established amd64 pins |

Managed sandbox alternatives: [E2B pricing](https://e2b.dev/pricing) and
[Daytona pricing](https://www.daytona.io/pricing) both quote 2 vCPU/8 GiB
compute+memory ~$0.2304/h before storage/plan extras (~$9.22 at 40h),
per-second/usage billing; [Modal pricing](https://frontend.modal.com/pricing)
shows default burstable sandbox $0.0207/h, not comparable fixed 2/8 resources;
[Modal network controls](https://modal.com/docs/guide/sandbox-networking)
support blocking outbound but default outbound allowed. Potential later
untrusted-code grader/synthetic workload candidates, not assumed to expose
required cgroup delegation, no-swap tmpfs mount, independent observer or
exact native runtime pins. Provider API/control plane and credentials must
be isolated from worker; no sandbox signup or API use. Codespaces and
hosted CI remain convenience environments, not evidence of full isolation.
Personal Hyper-V optional review has no cloud spend but host installation/
restart risk; work hardware excluded. No new compute fleet or workspace
manager required for a single qualification.

Decision: GCE E2 remains preferred candidate because E25/E26 reviewed
price and VM expiry/delete controls; comparable VPS offers could be options
if private account/cost and exact boundary reviewed. Do not choose solely on
nominal hourly price or repeat qualified tests for another provider.
No provider-specific code dependency: future optional Coder adapter can
wrap a qualified independent lifecycle path without changing study harness.
No account creation/access, billing changes, provision, model provider,
company access, native, live, rerun, smoke/pilot, or main merge. S3/S5
BLOCKED, S6/S7 HOLD. Owner decision needed on personal infrastructure option,
then exact pre-reviewed priced manifest and separate authorization.

## E28 — Personal headless host and future expansion (2026-12-17)

**ADAPT** prospective personal infrastructure alternatives; **HOLD** purchase,
setup, qualification and live/study. Base `f77d5539754761ff2c39202315bd0c60f0a65fc5`, #21 open with no
intervening claim. Owner asked about buying a headless personal Linux server
reachable by SSH, and expressed future interest in local inference. No
hardware purchased, no seller/account or company systems accessed. Public
hardware and software documentation and public retail examples only.

A personal x86-64 host (minimum 16 GiB, preferably 32 GiB+, 512 GiB–1 TiB SSD,
wired Ethernet, virtualization extensions/BIOS enabled) with Ubuntu Server
and [KVM/libvirt](https://ubuntu.com/server/docs/virtualization-libvirt/)
or [Proxmox VE](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview)
can provision independent no-NIC Linux test guests. Trusted host-only
management via SSH on LAN, optional personal VPN for remote access, never
expose unreviewed SSH or hypervisor admin publicly or install VPN in worker.
Default libvirt NAT is not acceptance: omit guest NIC, no host shares,
credentials, grader or checkout; exact image/artifacts and actual resource
limits/teardown E15/E24 still require qualification. Remote access host
not a guest network route. Dedicated home machine avoids cloud metadata
and compute billing dependencies but requires upfront spend, patching,
power, physical security, backups and uptime management; no automatic
availability or isolation claim. No company equipment.

Mini PC tradeoff: Intel N150 officially max 16 GB per [Intel specs](https://www.intel.com/content/www/us/en/products/sku/241636/intel-processor-n150-6m-cache-up-to-3-60-ghz/specifications.html);
refurbished business six-core micro or Ryzen 8-core mini with replaceable
RAM preferable for virtualization headroom. Compact machines usually lack
standard full-size GPU slots; future GPU inference favors conventional
ATX/mATX tower or verified expandable workstation, full-length PCIe x16,
room/airflow, PSU/cables matched to future card and replaceable where
possible. 32 GiB initial, 64 GiB expansion and 1 TiB SSD planning target;
no GPU needed for EGCA. Vendor/workstation PSU variants differ; inspect
specific listing, BIOS, PSU connectors/physical fit before purchase; do not
assume generic OEM supply supports a large GPU. [NVIDIA RTX 4060 Ti](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4060-4060ti/) has 8/16 GB versions;
[RTX 3090](https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090-3090ti/)
24 GB is a higher power/cooling class. Local inference future exploration
with [llama.cpp](https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix)
can start with CPU and quantization; GPU memory/model/context needs and
throughput unqualified, no model run or alternative study provider. Local
inference is a separate future project; frozen four-arm treatment/route
unchanged and no live execution authorized.

Indicative one-off hardware planning targets, not quote or purchase request:
$150–250 low-power mini, $250–350 refurbished/new higher RAM mini,
$300–500 expandable tower (used or parts depending exact configuration).
Public listing availability varies and cheap sellers unverified; buy only
from trusted seller after specific hardware/return review. Example energy
cost, not measured/utility tariff: at $0.15/kWh, 730h/month, 10/20/40 W
average=$1.10/$2.19/$4.38 per month; inference/load changes usage. Independent
[example mini power measurement](https://www.servethehome.com/dell-optiplex-7060-micro-tinyminimicro-at-65w-tdp-cpu-overview/3/)
shows variation by CPU/config. Upfront hardware may not beat short-lived E26
cloud compute on cost alone; broader ongoing home use and privacy are main
reasons to consider. E26 cloud candidate remains viable until owner chooses.
No purchase, setup, account, provider, credentials, live, native, model run,
smoke, pilot, billing or main changes. S3/S5 BLOCKED, S6/S7 HOLD.

## E29 — Personal existing host and independent review material check (2026-12-18)

**ADAPT** host selection and **HOLD** provisioning/live. Base `767462d1bddb2372f41d8012a7aa7482eea29f9d`,
#21 open/unassigned; latest coordination E28 and no newer ownership claim.
Owner selected the existing personal Intel MacBook Pro as first Linux
host candidate and requested separate hardware setup coordination while
study work continues independently. Historical owner information: 8 GiB
RAM and upgraded SSD, actual CPU/storage/available RAM and virtualization
unverified. No machine accessed or configured. Crucial correction:
E15 requires >=8 GiB **available** RAM before 4 GiB guest allocation,
with 4 GiB host reserve, >=32 GiB disk free; E28 proposed 16 GiB total
minimum. An 8 GiB-total machine is not demonstrated eligible and will
likely fail that planning precheck. Do not silently reduce the guest or
host reserve, enable swap to pass, or run on the bare host in place of
the disconnected guest. First inspect personal hardware/health without
destructive changes, then reversible live-USB compatibility and actual
Linux host inventory; separately review/approve any installation or
provisioning. If insufficient, prefer existing personal Surface Book
over purchase/cloud; PS4 experimental only, no new dependency. No Coder,
cluster, inference, new account, or employer-system use required.

Independent S4 source-only check at exact base above via GitHub connector:
read preregistration and R-001 architectural envelope from immutable pins
and compared exact LF text to the existing two review-materials excerpts
using the same section delimiters as `test_reviewer_packet.py::ReviewerTests.test_excerpt_derivation`.
Both matched (2/2); this was a static text comparison, not a local
unittest execution or new reviewer qualification.

| Existing reviewer material | Pinned source | Comparison |
| --- | --- | --- |
| `review-materials/rubric.md` | Protocol `3c14bd949e84116b1792d8ad08a15701fe0da1c6`, `research/egca-self-ablation-preregistration.md`, §12.1 through before §13 | Exact decoded LF excerpt, trailing newline: match |
| `review-materials/envelope.md` | Ponytail `6b108eb92c12b4556c5d061483b149546b1ed409`, `research/task-envelopes/R-001-click-option-source.md`, architectural envelope through before hidden-test design targets | Exact decoded LF excerpt, trailing newline: match |

Read existing `reviewer_packet.py` and its synthetic tests: pinned task,
baseline, envelope, rubric; explicit inventory/hash classification and
canary refusal; archive canonical metadata and opaque reviewer ID outside
reviewer-facing content. Both intentionally report human blinding false.
Reuse those mechanics, the existing R-001 neutrality correction and
8/8 historical calibration. Do not rerun tests or invent training output.
[Issue #9 milestone](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/9#issuecomment-5414603086)
still reports no treatment run at fixture authoring; not private absence
or cross-study identity evidence. R-001 is smoke-only; no output reuse
or D substitution. S4 remains BLOCKED. Next independent action when owner
available: confirm two independent humans and private prior-output
absence; training using existing frozen rubric and neutral non-study
practice material (not treatment output), independent raw six-dimension
ratings and separate guesses; never expose arm mapping, audit, logs,
credentials, hidden tests or reference solutions to reviewers, never
erase genuine product docs. No recruitment or reviewer spending now.
S2 prospective alias/recovery decision and S5 fresh actual account
observations also still required; no stale/retired toy approval transfer.

No executable change, tests, MacBook access, purchase, cloud or provider
access, native/model/turn, reservation, replay, smoke, pilot, billing/auth
settings or main merge. Source and frozen proposal unchanged. S3/S4/S5
BLOCKED, S6/S7 HOLD. Reuse E14/E19 scoped evidence and E20 refusal.

### E29 host preflight (2026-12-18)

**ADAPT the plan. HOLD installation and VM provisioning.** Research base
`cc369d596e44de37c31c032c2b7393c41d02598c`, [#21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21).
Owner dedicates this Intel laptop to EGCA alone. Historical 8 GiB and
replacement SSD remain unverified today. No target session available.
Only the procedure has been reviewed. Record sanitized results here after
observation, with UTC time, boot environment and exact version/digest.
Keep serials, raw logs, network details, keys and backup paths private.

#### First check on the Mac

Check case, trackpad and charger [before power](https://support.apple.com/guide/macbook-pro/apd9b8f7aa11/mac). If swollen, damaged or
abnormally hot, stop, leave disconnected and seek service. If safe, use
macOS Terminal as the ordinary user. No downloads or remote login.

```bash
sysctl hw.model hw.memsize machdep.cpu.brand_string kern.hv_support
sw_vers -productVersion
LC_ALL=C system_profiler SPPowerDataType | grep -E 'Cycle Count:|Condition:|Full Charge Capacity|Maximum Capacity:|Charging:|Connected:'
for d in $(diskutil list internal physical | awk '/^\/dev\/disk[0-9]+ \(internal, physical\):/ {print $1}'); do
  diskutil info "$d" | grep -E 'Device / Media Name:|Protocol:|SMART Status:|Disk Size:|Solid State:'
done
df -k / | awk 'NR==2 {print "macOS free GiB (estimate)",int($4/1048576)}'
```

- Check [battery condition](https://support.apple.com/guide/mac-help/mh20865/mac),
  cycles, stable AC and [physical disk health](https://support.apple.com/guide/mac-help/mchlp2548/mac).
  Missing fields or unsupported SMART stay unknown. Inspect System Information
  → Power and Disk Utility → View → Show All Devices → physical SSD → Info
  locally if needed. Resolve service warnings before unattended use. A failing
  disk or I/O errors stop testing for data recovery. A good summary alone
  cannot rule out wear or errors. No repair, erase or stress test.
- `hw.memsize: 8589934592` means 8 GiB installed. This rules out E15
  on this host even if Linux is its only workload. Stop the VM-host path,
  skip installation and assess the personal Surface candidate independently.
  A live check could still document compatibility but cannot fix the shortfall.
  With 16 GiB (17179869184 bytes), continue to measurement. Neither total
  RAM nor [Apple hypervisor support](https://developer.apple.com/documentation/hypervisor)
  proves KVM eligibility. Never pool RAM across nodes, count swap or substitute
  bare-host execution.

#### Reversible Linux compatibility check

1. Confirm a restorable backup and working macOS recovery route. Use a trusted
   personal machine and a supported [Ubuntu 24.04 LTS amd64 Desktop](https://releases.ubuntu.com/24.04/)
   live image. Record exact point release, filename, signer fingerprint and
   SHA-256. [Authenticate the signed checksum list and match the ISO](https://ubuntu.com/tutorials/how-to-verify-ubuntu).
   Stop on any ambiguity. Desktop tests hardware only. Server and guest
   images need independent verification.
2. Prefer existing verified media. Writing a USB erases it. Require explicit
   approval of the specific expendable USB by model and capacity before writing.
   Disconnect unrelated storage and verify the written medium. Hold
   [Option at power-on](https://support.apple.com/en-us/102603), choose external
   EFI Boot once and [Try Ubuntu](https://ubuntu.com/desktop/docs/en/latest/tutorial/try-ubuntu-desktop/).
   Stay offline initially. Do not select Install, open internal volumes,
   repair filesystems, change firmware settings or enable SSH.
3. Inspect `lsblk -o NAME,TYPE,SIZE,TRAN,FSTYPE,MOUNTPOINTS` and
   `swapon --show` locally first. Stop on internal mounts, active swap
   or uncertain device identity. Confirm SSD detection, keyboard, trackpad,
   display, AC, cooling and wired adapter link on a trusted personal LAN.
   Check Wi-Fi detection only if useful. Do not install drivers in the trial.
   Run the inventory below, power off, remove USB and verify macOS boots.

#### Linux inventory

Use a normal shell. Record live and installed observations separately.
Missing tools or denied KVM access in a live session leave the installed
configuration unverified. No module loads, daemon starts or VM creation.

```bash
uname -smr
grep '^PRETTY_NAME=' /etc/os-release
cat /proc/1/comm
stat -fc %T /sys/fs/cgroup
cat /sys/fs/cgroup/cgroup.controllers
awk '/^(MemTotal|MemAvailable|SwapTotal):/ {print $1,$2,"KiB"}' /proc/meminfo
grep -qw vmx /proc/cpuinfo && echo vmx=visible || echo vmx=unconfirmed
for tool in qemu-system-x86_64 virsh virt-install virt-host-validate; do
  if command -v "$tool" >/dev/null; then echo "$tool=present"; else echo "$tool=absent"; fi
done
python3 -I -B - <<'PY'
import fcntl, os
try:
    fd = os.open("/dev/kvm", os.O_RDWR | os.O_CLOEXEC)
    try:
        print("kvm_api", fcntl.ioctl(fd, 0xAE00, 0))  # KVM_GET_API_VERSION on x86
    finally:
        os.close(fd)
except OSError as exc:
    print("kvm_unconfirmed_errno", exc.errno)
PY
```

Expect x86_64, VMX, [KVM API 12](https://docs.kernel.org/virt/kvm/api.html),
systemd PID 1, cgroup2fs and cpu/memory/pids. Check KVM under the intended
hypervisor execution identity before acceptance. A device query and root
controller list prove neither guest lifecycle nor delegation. Do not grant
the worker KVM, libvirt socket, cgroup control or administrative access.

#### Installation and host management plan

Only if the candidate remains viable, present a separate installation
decision with exact signed Ubuntu Server 24.04 LTS amd64 media, target
model/capacity, current partition map, proposed EFI and Linux root layout,
encryption/unlock implications, tested restore path and explicit data loss.
Prefer one minimal dedicated host with no swap, one local VM store and no
extra services. **Wait for explicit owner approval before partitioning or
installing.** No unattended disk selection. Keep physical console access.

- After approval, patch OS, firmware as applicable and CPU microcode from
  trusted sources. Check storage health (including media errors and wear
  where available), thermal stability, AC/lid behavior, reboot and recovery.
  Verify security updates, time sync, AppArmor enforcement and actual listening
  sockets. Keep the host attended until reliable.
- [SSH](https://ubuntu.com/server/docs/how-to/security/openssh-server/) on
  the host only. Stage a dedicated Ed25519 public key for a named non-root
  operator. Keep the passphrase-protected private key on the personal client.
  Before exposing SSH, [default-deny inbound](https://ubuntu.com/server/docs/how-to/security/firewalls/)
  for IPv4 and IPv6, allow TCP 22 only from the trusted management client.
  No router forwarding or remote libvirt listener. Verify the [effective settings](https://man.openbsd.org/sshd_config)
  `AuthenticationMethods publickey`, `PubkeyAuthentication yes`,
  `PasswordAuthentication no`, `KbdInteractiveAuthentication no`,
  `PermitRootLogin no`, `DisableForwarding yes` and a narrow `AllowUsers`.
  Check `sshd -t` and `sshd -T -C` with the actual connection parameters.
  Verify host fingerprint at the console, a second key-only login and
  refusal from outside the allowed source before closing the console.
- Review [KVM/libvirt](https://ubuntu.com/server/docs/how-to/virtualisation/libvirt/)
  package versions, local system connection and `virt-host-validate qemu`
  results. Inspect domain capabilities, security confinement, storage and
  networks locally. No default NAT attachment, bridging or guest NIC.

#### Decision before any guest

Apply [E15](#e15--dedicated-personal-linux-boundary-plan-2026-12-17)
on the installed host with normal services running. Measure again immediately
before allocation and after any relevant change. Require Linux
[MemAvailable](https://docs.kernel.org/filesystems/proc.html) ≥ 8388608 KiB
and ≥ 33554432 available 1 KiB blocks via `df -Pk` on the actual verified
persistent VM store. Exclude live overlay, macOS free space, thin promises
and swap. Account for quotas, QEMU overhead and other consumers. For one
2-vCPU, fixed 4 GiB, 16 GiB guest require ≥ 4 GiB host memory available and
≥ 16 GiB disk free after allocation. Stop on shortfall or uncertainty.

Freeze exact host, hypervisor, guest and inert artifact pins before separate
provisioning approval. Follow [E24 steps 1–3](#e24--personal-workspace-vertical-slice-acceptance-contract-2026-12-17)
unchanged, including independent no-NIC/no-share readback, external crash
cleanup, replay refusal, aggregate denial counters and bounded noswap tmpfs
byte/inode exhaustion. Reuse the existing controller. No orchestration,
company resources, inference, model traffic, smoke or pilot. S3 stays BLOCKED.

### E29 MacBook inventory decision (2026-12-18)

**REJECT this configuration as the E15 VM host.** Base
`e47f426db107140515d837fd427b95313d61ce28`, #21. Owner supplied filtered macOS Terminal
output for the dedicated personal Intel laptop. This is a transcription of
observed fields, with no direct session or independent hardware inspection.
Exact collection time unavailable. Treat power and space as point-in-time
observations only. Revisit the capacity decision on changed hardware or
contrary inventory evidence.

- `sysctl hw.memsize` returned 8589934592 bytes, exactly 8388608 KiB
  installed. [E15](#e15--dedicated-personal-linux-boundary-plan-2026-12-17)
  requires that much **available** before allocating the 4 GiB guest with
  4 GiB host reserve. [Linux memory accounting](https://docs.kernel.org/filesystems/proc.html)
  excludes reserved and kernel memory from usable RAM. Even with exclusive
  use the installed ceiling leaves no room for that overhead. This is a
  capacity exclusion, not a measured Linux value or a failed KVM test.
- `kern.hv_support=1` indicates macOS hypervisor support. The CPU brand
  string was absent. KVM, libvirt and delegated resources remain untested.
- `system_profiler SPPowerDataType` reported AC connected, charging and
  [Service Recommended](https://support.apple.com/en-us/108376).
  Physical condition unknown. Do not infer swelling from the status.
- The initial disk filter failed to parse. Corrected `diskutil info`
  output identified a PCI device named as an SSD but reported solid state
  negative and SMART unsupported. Health remains unknown. `df -k /`
  showed ample macOS space. No persistent Linux VM store was measured.

Stop before media preparation, Linux installation, SSH changes or provisioning.
Check the personal Surface Book 2 installed RAM first if available. Apply the
same preflight and [E24](#e24--personal-workspace-vertical-slice-acceptance-contract-2026-12-17)
independently. No bare-host substitution, smaller reserve, swap credit,
purchase or cloud fallback. S3 remains BLOCKED and S6/S7 HOLD.

## E30 — Dedicated-host capacity experiment deferred; cloud-first (2026-12-18)

**ADAPT planning; HOLD execution.** Base `ff019e8915e09c44944159076636725a64060edd`, #21 open, no
newer active ownership claim. Owner requested recording a prospective
dedicated-host memory reserve qualification, then returning to cloud-hosted
options for the immediate study. E29 MacBook rejection under the current E15
planning floor stands: confirmed 8 GiB installed, battery service recommended,
SSD health unknown. No new Linux/KVM evidence. No hardware installation,
reserve amendment, guest provisioning or cloud account activity authorized.

### Prospective home-host capacity experiment (deferred)

The E15 4 GiB host reserve is a planning safety floor, not measured minimum.
A dedicated host may have less unrelated load, but usable memory is not
total installed RAM. Keep E15 unchanged for qualification; a separately
reviewed/authorized exploratory experiment would need its own bounded launch
precheck and emergency cutoff before testing below that floor. It is not
a way to silently pass E15 or bypass E24.

- After hardware health, stable installed host, actual KVM eligibility and
  pinned software/media checks, measure 30 minutes of idle baseline using
  [MemAvailable](https://docs.kernel.org/filesystems/proc.html),
  [PSI](https://docs.kernel.org/accounting/psi.html), swap I/O, CPU and
  management responsiveness. Record baseline variability and peak usage.
- Prospectively evaluate 1, 2, 3, 4 GiB guest allocations sequentially,
  one disposable no-NIC/no-share guest only, finite inert physically touched
  memory, no overcommit/swap credit or model/client. Do not advance after a
  refused stage; no guest launch unless measured available memory covers
  its complete budget, hypervisor overhead and reviewed safety margin.
  Independent outside watchdog with conservative preemptive abort threshold
  above the experimental floor and bounded cleanup; abort on lost monitoring.
- Candidate exploratory floor 1.5 GiB available host RAM, partial memory
  pressure below 1% sustained (define window and baseline before run),
  no sustained full stalls, zero host/unexpected guest OOM, no increase in
  swap activity, agreed management response tolerance, actual resource
  enforcement, no survivors and return within idle variability. Define
  precise sampling, windows, tolerance and cutoff prospectively; these
  values are proposals, not qualified minima or executable approval.
  Distinguish intentional bounded guest cgroup OOM negative test from host
  capacity failure. Never intentionally exhaust host memory.
- For a passing largest allocation, repeat across three cold boots and
  one 60-minute sustained inert rehearsal with worst declared synthetic
  load, bounded fault/cleanup, byte/inode/no-swap checks and independent
  receipts. Derive reserve from measured minima plus explicit margin,
  not a target chosen to make an 8 GiB machine pass; any amendment must
  be reviewed separately before use. Scope to exact host/configuration,
  workload, versions and concurrency; no study/native/provider qualification.
- Adopt only after predeclared criteria pass and review; adapt only if a
  smaller guest is independently sufficient without weakening boundaries;
  reject on failure/unsafe pressure, repeat only for material new evidence.
  This work is deferred; no repeat of already qualified fake tests.

### Cloud-first next candidate

Rechecked public Google documentation: [nested virtualization](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/overview)
supports Linux KVM on eligible VMs, excludes E2; [general-purpose pricing](https://cloud.google.com/products/compute/pricing/general-purpose)
still lists E2-standard-2 USD 0.06701142/h, N2-standard-4 USD 0.194236/h
in reference tariff (region/actual quote unverified);
[VM lifetime limit](https://docs.cloud.google.com/compute/docs/instances/limit-vm-runtime)
documents stop/delete options. Four-hour compute only: ~$0.27 E2 or
~$0.78 N2. Prior E25/E26 disk/IP estimates ~$0.32/$0.82 total respectively
before unverified extras. Not a quote or guaranteed hard spend cap.

Recommend E25 N2-standard-4 (4 vCPU/16 GiB) as next **candidate** for one
disposable personal L1 host, ordinary KVM/libvirt (no Firecracker or Coder),
one fixed 2 vCPU/4 GiB/16 GiB no-NIC L2 guest, actual E15 headroom and E24
acceptance. ~$0.51 greater four-hour compute estimate than E2 is a small
trade for retaining existing no-NIC guest design rather than qualifying a
different trust boundary first. Cloud metadata exposure/OS login, host
credentials, project access and teardown are separate outer-host concerns;
no attached L1 service account for the proposed qualification, no host paths/metadata/credentials
or grader accessible to disconnected L2. Verify actual eligibility/zone,
image/provenance, ownership, limits, network/device inventory and expiry,
deletion of instance and storage, no retained billable resources; exact
cost/account/provisioning proposal and separate owner authorization pending.
E26 direct E2 remains a possible cheaper path if its different worker
boundary independently meets the prospective equivalent requirements.
No always-on instance, no provider account access or provision, no
billing/auth/settings change. No model/provider turn, reservation, replay,
smoke, pilot, or main merge. S2/S3/S4/S5 BLOCKED, S6/S7 HOLD.

## E31 — Personal GCE preprovision contract (2026-12-18)

**GO for planning only; HOLD resources and live execution.** Base
`22e2cc6b479882be8df7cf47f8668771654778fd`, #21 open, no newer active ownership claim at review.
Owner accepted E30's N2 recommendation and reports a personal Google account
but no Cloud project. Project ownership, billing, Compute Engine API, quota,
availability and actual quote are therefore **BLOCKED/unverified**.
No project, account, billing or API changes made. The owner must establish
a strictly personal project (no employer organization, billing, IAM or
credentials) before further project-specific preflight. Stop at any
billing/account decision for the owner; no free-trial assumption.

| Proposed outer host (L1) | Pin or acceptance |
| --- | --- |
| Region/zone | Candidate us-east1-b (South Carolina), N2 eligible in public [zone inventory](https://cloud.google.com/compute/docs/regions-zones); actual availability/quota unverified. |
| Machine | One non-Spot n2-standard-4, 4 vCPU/16 GiB; [nested virtualization enabled](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/enabling); confirm Intel VMX, KVM API 12 under hypervisor identity, systemd/cgroup2, no swap, E15 measured headroom. Do not rely on nominal size. |
| Boot disk | 64 GiB balanced persistent disk, auto-delete, no extra persistent disks/snapshots. Verify actual available bytes and quota before/after guest allocation. |
| Host image | Official free-license Ubuntu 24.04 LTS amd64, ubuntu-os-cloud project, exact immutable image name and ID selected after owner preflight; moving family or tag insufficient. Signed package provenance and exact installed KVM/QEMU/libvirt/kernel versions still unverified. |
| Network | Dedicated personal VPC/subnet and scoped IAP TCP 22 ingress (35.235.240.0/20), no public SSH, no attached service account, no cloud credentials on host/guest. Candidate temporary ephemeral IPv4 for trusted L1 package/image acquisition only; remove before guest testing and verify IAP access and no internet route for guest. No NAT, static IP, LB or unrelated project changes. L1 metadata may be reachable; L2 must have no path to it. |
| Lifecycle | Exact named resources and IDs, no automatic restart or live migration, absolute UTC termination time within four hours of approved start and DELETE action, auto-delete disk. No extensions or restart-to-reset. Read back effective conditions before testing; abort if unsupported. |

Public [N2 price](https://cloud.google.com/products/compute/pricing/general-purpose)
reference USD 0.194236/h x 4 = 0.776944; illustrative balanced disk rate
0.10/GiB-month x 64 x 4/730 = 0.0351
([disk pricing](https://cloud.google.com/compute/disks-image-pricing));
[ephemeral IPv4](https://cloud.google.com/vpc/network-pricing) 0.005/h x 4
= 0.02. Baseline approximately USD 0.83 before network/logging/tax/other
charges; verify region and actual quote in personal project. No credits
assumed. USD 5 is a proposed planning allowance, not an approved spend or
hard cap; [budget alerts](https://cloud.google.com/billing/docs/how-to/budgets)
do not cap usage. The [absolute VM lifetime control](https://docs.cloud.google.com/compute/docs/instances/limit-vm-runtime)
does not prove cleanup; owner must verify deletion separately. No recurring
host, Coder, Firecracker, reservations or on-demand capacity purchase yet.

### Owner preflight and staged acceptance

1. Owner creates only the dedicated personal project when ready using
   [project management](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects).
   Confirm personal account, no employer organization, personal billing
   eligibility and Compute Engine API status; owner alone decides any
   billing/API enablement. Do not create a VM. Keep account/project
   identifiers, keys and raw console receipts private. Return sanitized
   booleans, actual zone/type/quota/price and exact official image identity.
   If access is unavailable or ownership ambiguous, stop. No company fallback.
2. Before separate provisioning decision, freeze exact VM/network/disk
   configuration, price and absolute expiry, acquisition route, deletion
   inventory and owner operator identity. Verify official
   [IAP TCP forwarding](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding)
   access plan; no broad IAM grants. Exact guest Ubuntu 24.04 LTS Server
   amd64 release, trusted signature fingerprint and SHA-256, installed
   package/hypervisor manifest, inert source inventory and test commands
   remain blockers. Pin source revision and LF hashes, do not copy repo,
   credentials, grader, real task material or native client.
3. Only after separate exact approval, provision one L1, verify configured
   expiry/ownership/limits and E15 >=8 GiB MemAvailable and >=32 GiB
   available actual VM store before allocation; >=4 GiB and >=16 GiB after.
   If health, management, image or capacity fails, stop and delete. One
   fixed 2-vCPU/4-GiB/16-GiB L2 guest, no NIC, no host disk/share/agent or
   credential channel, read-only allowlisted inert ISO, bounded serial
   metadata only. Independent domain/config and host observations before
   any inert workload. Preserve E24 lifecycle/crash/external whole-domain
   teardown and duplicate-launch refusal; E15 aggregate CPU/memory/PID,
   noswap tmpfs bytes/inodes and under-limit positive must be independently
   proven on this boundary. Use existing recorder/watchdog/controller and
   existing fake probes where applicable. No repeat of unrelated qualified
   E14 mechanics or E19 Docker positive cases on the same old boundary.
   Scope any new passes to exact host/guest and enforcement mechanism.
4. Independent host deadline and cleanup outside the guest; existing
   whole-process watchdog within its scoped controller path. Stop on any
   lost monitoring, unexpected egress/mount/access, missing pins, failed
   check, ambiguity, exceeded cost/time or cleanup failure. Never replay
   an ambiguous launch. Remove guest and staging, confirm no processes or
   relay; then delete designated L1 and its disk plus only the dedicated
   network resources created for this scope, verify absence/no retained
   addresses/disks/snapshots or other billable artifacts. Record sanitized
   IDs/hashes, negative receipts, exit statuses and observed cost (billing
   can lag); no success from expiry alone. No deletion of unrelated
   resources. Unverified cleanup is a blocker.

E31 is a paper plan, not an executable command or infrastructure pass.
S2/S3/S4/S5 BLOCKED, S6/S7 HOLD. Existing historical attempts, original D pin,
frozen smoke proposal, E15/E24, launcher guards, and E30 home reserve
experiment unchanged. No live turn, native client, model-provider access,
auth/billing/settings change, reservation, smoke, pilot or main merge.

## E32 — Personal cloud project and compute preflight (2026-12-18)

**ADAPT; partial cloud prerequisites verified. HOLD provisioning and native
execution.** Base `a054c691fda0628b274531b1a517efd13970e54f`, #21 open/unassigned.
Reconciles the prior [unpublished cloud preflight receipt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7854601097)
and the owner's subsequent Compute Engine enablement. Prior doc-only
candidate 2e87244870c1de2213c48025b98b27341c6ba117 was refused by the ref
lease; retain concurrent Farooq research audit, do not overwrite it.
Read-only owner-opened personal console; no account identifiers/raw
receipts in repository.

| Preflight observation | Decision |
| --- | --- |
| Project and billing | Personal account, direct linked trial billing, USD 300 remaining and 90 days (through March 19 2027), USD 0 reported at prior observation, charges can lag. No paid activation or change by reviewer. |
| Ancestry/IAM | Project ancestry popup listed project alone (no organization/folder shown); console IAM visible rows: personal owner and default Compute Engine service account. No employer identity shown. Not a complete inherited/service-agent policy audit. Do not attach default service account. |
| Service | Owner enabled compute.googleapis.com; service details explicitly Enabled. Earlier enabled-list had no IAP; no IAP enablement/credential creation by reviewer. |
| N2 CPU quota | us-east1 N2 CPUs 200, used 0; us-east1-b zonal limit unlimited, used 0. Generic regional CPUs 200, used 0. Not capacity reservation or actual launch eligibility. |
| Storage quota | us-east1 Persistent Disk SSD 250 GB, 0 used; standard disk 2048 GB, 0 used. [Allocation quotas](https://cloud.google.com/compute/resource-usage) group balanced PD with SSD. Network count 1/5 and firewall rules 3/100 on quota view. No IP/global CPU/final resource quota readback yet. |
| Candidate form | Unsaved n2-standard-4, us-east1-b, 4 vCPU/16 GB and 64 GB balanced PD, Standard model, UI said currently available. Availability can change and no actual capacity allocated. Date-based lifetime and Delete action offered; no exact expiry entered on draft. |
| Host image | Public Ubuntu 24.04 LTS x86/64 amd64 noble, free license, built 2026-12-17; equivalent code showed exact name `projects/ubuntu-os-cloud/global/images/ubuntu-2404-noble-amd64-v20261217`. Numeric image ID/status and package manifest not yet read back. |
| Cost | Form estimated USD 119.51/month including USD 28.68 sustained-use discount. Do NOT assume that discount for four-hour use. Undiscounted compute 141.79/730 x 4 = 0.777, disk 6.40/730 x 4 = 0.035, E31 ephemeral IPv4 0.02; baseline ~0.83 before extras. $5 remains planning allowance, not approval/cap. |

The equivalent-code draft is **not an executable candidate**: default VPC,
default attached service account/scopes, migrate/restart defaults, OS
configuration metadata and Ops Agent installation/policy, any reservation
affinity and missing exact expiry are unacceptable. No generated command
was copied or run. Draft discarded via Cancel. Use a reviewed explicit
configuration, not console defaults. [Official nested enablement](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/enabling)
documents the explicit gcloud flag and REST field; nested option not
verified in UI and trial admission not observed. [Trial conditions](https://cloud.google.com/terms/free-trial)
limit concurrent cores to eight and can exclude features: candidate four
vCPUs fit that stated limit, but trial eligibility remains unverified.
No upgrade or workaround.

### Remaining preprovision checks (owner read-only)

Use an already installed personal gcloud CLI, authenticated only to the
owner's personal account; do not sign in with employer credentials or
create Cloud Shell/VM as a substitute. First confirm active identity
locally and explicit project, no raw outputs to repository. Commands are
read-only, placeholders intentionally non-executable until owner sets the
personal project variable. Stop on denied access, unrecognized identity
or service enable/upgrade prompts. No project default mutation.

```powershell
# Set $P to the exact personal project ID in the owner's terminal.
# Verify active account locally; do not share its email address.
gcloud auth list --filter=status:ACTIVE --format='value(account)'
gcloud projects describe $P --format='json(lifecycleState,parent)'
gcloud compute machine-types describe n2-standard-4 --project=$P --zone=us-east1-b --format='json(name,guestCpus,memoryMb)'
gcloud compute images describe ubuntu-2404-noble-amd64-v20261217 --project=ubuntu-os-cloud --format='json(name,id,status,architecture,creationTimestamp,deprecated)'
gcloud compute regions describe us-east1 --project=$P --format='json(quotas)'
gcloud compute project-info describe --project=$P --format='json(quotas)'
gcloud services list --enabled --project=$P --filter='config.name=iap.googleapis.com' --format='value(config.name)'
```

Review only required quota values, image ID/name/status/architecture and
parent absence as sanitized receipt. Do not rely on old quota snapshot
at launch. [IAP TCP forwarding](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding)
allows existing Owner role; no new broad IAM grant required. If IAP service
enablement is needed, separate owner-only decision without paid activation.
Use dedicated VPC/subnet and target-scoped TCP 22 only from
35.235.240.0/20; no public ingress, default network, service account,
agent installs, snapshots or reservation. Exact infrastructure changes
(firewall/network, guest image acquisition and deletion, etc.) require
separate concrete approval. Pin exact official L2 ISO/signature/digest,
source-only inert inventory and hypervisor/package manifest strategy,
absolute expiry and cleanup inventory before launch. Actual KVM API,
headroom, no-NIC guest, no host shares, teardown and hard aggregate
resource limits must then be measured under E15/E24, not inferred.

No resource created, no cloud/model provider route exercised, no native
client, smoke/pilot, billing/auth change or historical attempt replay.
E15/E24, frozen proposal, D pin, historical guards and E30 capacity
experiment retained. S2/S3/S4/S5 BLOCKED, S6/S7 HOLD.

## E33 — Owner CLI cloud preflight (2026-12-18)

Reviewed research base `305ace8e76cccd2c15fd4cb3bc73a3b26101a7e9`, #21 open/unassigned, no newer active
ownership claim; retained the concurrent four-paper/R-005 review. Owner
installed and authenticated personal gcloud CLI and supplied the output of
E32 read-only queries. The CLI uses the owner's default configuration;
dedicated credential-store isolation is not verified. No agent access to
credentials, raw account output, or company systems. The supplied transcript
contains successful JSON responses and no shown errors, not independently
observed exit codes; retain only the following allowlisted facts.

| E32 check | E33 owner receipt |
| --- | --- |
| Project | ACTIVE; parent field absent in response, corroborates E32 project-only ancestry. |
| Machine | us-east1-b n2-standard-4, guestCpus 4, memoryMb 16384. |
| Official host image | ubuntu-os-cloud / `ubuntu-2404-noble-amd64-v20261217`; numeric ID `5745123394057043663`, READY, X86_64, created 2026-12-17T02:57:38.123-08:00; no deprecated field returned. Name and ID pin, not a byte digest or boot receipt. |
| Regional quotas (limit/used) | CPUS 200/0, N2_CPUS 200/0, SSD_TOTAL_GB 250/0, DISKS_TOTAL_GB 2048/0, IN_USE_ADDRESSES 8/0, STATIC_ADDRESSES 8/0, INTERNAL_ADDRESSES 200/0, INSTANCES 24/0, PREEMPTIBLE_CPUS 0/0 (not using Spot). |
| Global quotas (limit/used) | CPUS_ALL_REGIONS 12/0, IN_USE_ADDRESSES 8/0, NETWORKS 5/1, FIREWALLS 100/4, SUBNETWORKS 100/0, ROUTES 200/0. Firewall count differs from E32's 3; do not infer ownership or modify any existing rules. Inspect dedicated scope before creation. |
| IAP | Enabled-service filter returned no rows/no visible errors. Treat as not confirmed enabled; corroborates E32. |

Displayed quota is sufficient for the single proposed four-vCPU non-Spot
host and 64 GiB balanced disk, subject to fresh readback and trial
eligibility. Trial eight concurrent core limit is distinct from displayed
quota. No reservation, actual zone admission, nested virtualization or
resource enforcement demonstrated. E32 cost estimate unchanged (about
USD 0.83 baseline for four hours; USD 5 planning allowance not a cap or
authorization).

**Next owner-only step:** enable `iap.googleapis.com` in the exact personal
project using `gcloud services enable iap.googleapis.com --project=$P`, then
repeat E32 enabled-service query and confirm exit code 0 and exact service
name. Stop on denial, billing/upgrade/terms or broader IAM prompts. No
credential grants or default network changes. IAP service enabled would
not establish actual SSH access. Before any separate provisioning approval,
retain E31/E15/E24: exact guest ISO and independently checked signed SHA-256,
package/hypervisor provenance strategy, inert source revision and LF hashes,
dedicated scoped network, no service account, no-NIC L2, exact UTC expiry
and deletion inventory. Recheck quotas and cost. No provisioning, native
client, model/provider route, reservation, billing/auth change, live turn,
retry, smoke or pilot. E15/E24, frozen proposal, D pin and consumed attempts
unchanged. S2/S3/S4/S5 BLOCKED; S6/S7 HOLD.

## E34 — IAP and guest image reference pin (2026-12-18)

Base `c8f6bff23312c24a8d0de2f83de7df47dd832744`; #21 open/unassigned, checked latest comments, no
intervening active ownership claim. Owner reports IAP enabled and verified
after E33 owner-only enablement/readback request. Accept service enablement
as an owner report, not independent output, IAM audit, or actual SSH/tunnel
receipt. No account or cloud resources accessed by reviewer.

### Public references and exact expected image

[Canonical release directory](https://releases.ubuntu.com/24.04.5/) and
[checksum manifest](https://releases.ubuntu.com/24.04.5/SHA256SUMS) list the
proposed L2 Ubuntu Server image `ubuntu-24.04.5-live-server-amd64.iso`,
SHA-256 `97f3d7ffb032c3eb3b23d2c8be9cc76e60c2c1f2c0146ba5ba9fe01cafae0fd8`.
[Canonical image-verification guidance](https://documentation.ubuntu.com/security/software-integrity/image-verification/)
publishes CD Image Automatic Signing Key fingerprint
`843938DF228D22F7B3742BC0D94AA3F0EFE21092`. This is an expected
reference pin, **not** acquired/verified media. No ISO download performed.
At separately approved acquisition, use exact release URL and filename,
retrieve matching SHA256SUMS and detached SHA256SUMS.gpg, obtain the
official archive keyring in a private stage, compare the full fingerprint
to Canonical's published value, isolate only that trusted signing key,
require successful signature validation by that key and exactly one
matching digest row, then compare actual ISO bytes to both the signed row
and the recorded expected digest. Fail on mismatch, ambiguous signer,
unsupported tooling or missing file; no fallback release or ignored
signature. Package install and exact dpkg/kernel/QEMU/libvirt inventory
must be captured before any E24 test. Only signed official packages,
minimal installed components; no native client, credentials, repo or grader.
Acquisition may occur on approved L1; no additional guest NIC for install,
use offline installer/media and explicitly verify dependencies before tests.

[Google nested-virtualization policy guidance](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/managing-constraint)
requires both managed and legacy effective constraints checked. An explicit
unenforced rule or documented NOT_FOUND due to project having no organization
can establish that particular policy is not enforced; a generic denial,
disabled API or ambiguous result does not. [Supported nested VM restrictions](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/overview)
exclude E2; N2/Linux KVM remains the candidate, not a trial admission receipt.
No restriction change, API enablement or upgrade to make a check pass.

### Next read-only preflight (owner's personal CLI)

Use exact personal project variable from E32. Do not run through a work
account, accept API enablement prompts, print raw metadata values, or change
organization policy. Return only policy result classification/exit code and
metadata key names (not their contents), and counts of colliding names.
Stop on denial or unexpected result.

```powershell
gcloud org-policies describe compute.managed.disableNestedVirtualization --effective --project=$P --format='json(spec.rules)'
gcloud org-policies describe compute.disableNestedVirtualization --effective --project=$P --format='json(spec.rules)'
gcloud compute project-info describe --project=$P --flatten='commonInstanceMetadata.items[]' --format='value(commonInstanceMetadata.items.key)'
```

For policy replies, inspect conditional rules locally; do not treat a mixed
or conditional result as unconditional permission. Project metadata may
contain startup scripts, SSH keys, OS Login or management overrides; inspect
locally before selecting the per-instance settings. Never share credential
or script values. No clearing/changing project-wide metadata. Use a fresh
dedicated network/resource namespace; verify proposed exact names absent
before separate approval and immediately before creating. Existing project
resources are out of scope.

### Provisioning draft refinements (non-executable)

- E31 N2 4/16, 64 GiB balanced boot disk, exact E33 host image name+ID,
  us-east1-b, one standard instance only. [CLI reference](https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/create)
  confirms explicit nested-virtualization, no-service-account/no-scopes,
  no-reservation affinity, TERMINATE maintenance and no-restart settings.
  No default network or template. Exact names, new scoped firewall,
  no project SSH keys and owner-only management path must be reviewed
  after metadata preflight; use a dedicated instance-only SSH identity,
  no project-wide key registration. No provisioning request issued.
- Explicit [absolute lifetime](https://docs.cloud.google.com/compute/docs/instances/limit-vm-runtime)
  termination-time and DELETE action, not relative duration reset at restart.
  Absolute expiry is removed from effective schedule while stopped/suspended;
  do not stop/suspend/restart to pause, delete and independently verify
  disk/network inventory. Reject unsupported schedule/identity/metadata.
- L1 acquisition-only temporary IPv4; no public ingress, project-wide
  SSH keys, attached service account, agent identity or credential copied
  onto L1; disable IP before L2 boot and prove IAP management remains
  functional. Fresh no-NIC L2 with no shares, virtual disk and verified
  read-only media only. No study source transferred in initial host/boot
  capability probe. Subsequent resource/lifecycle probe sources must be
  reviewed and exact LF hashes pinned before transfer, not guessed or
  copied from earlier Linux inventory. E11/E14 source/test results retained
  and not repeated on unchanged path; reuse applicable watchdog and
  existing fake evidence, no second launcher. Scope new tests only to E24
  guest lifecycle and E15 aggregate cgroups/tmpfs, independent teardown.
- Before resource creation separately review exact config including
  resource names, trigger/time window, owner identity, observed cost,
  package provenance/acquisition, negative cases and deletion inventory.
  One non-Spot attempt with absolute <=4 h deadline, E32 ~$0.83 baseline
  ($5 planning allowance not cap or authorization); no replay or extension.
  Actual nested KVM, headroom, signed guest bytes and guest isolation
  cannot be qualified by docs or API metadata. No live router or account
  connectivity test; no model/provider, smoke, pilot, billing/auth change.

S3 remains BLOCKED: IAP enablement owner-confirmed, image reference pin
complete, not actual resource enforcement, guest verification or approval.
S2/S4/S5 BLOCKED, S6/S7 HOLD. E15/E24, original D, frozen proposal, both
consumed attempts and historical guards unchanged.

## E35 — Owner policy and metadata preflight (2026-12-18)

Base `33c0d1ea5569775f6017de3314570963e0bccd36`; #21 open/unassigned; latest concurrent
research handoffs reviewed. The cumulative two-study plan is retained:
continue only decision-changing offline checks; no added readiness gates.
Owner relayed results from Codex running on the personal Windows machine
for the E34 commands, not independent agent-observed CLI output.

- Both managed and legacy effective nested virtualization policy queries
  failed with Organization Policy API disabled (`orgpolicy.googleapis.com`).
  Enforcement remains unknown; this is **not** the documented NOT_FOUND
  because the project has no organization, and does not establish a deny.
- Project metadata key query succeeded and returned no keys. No inherited
  project-wide metadata keys observed; not an IAM, instance metadata or
  future-state guarantee. No policy, API or cloud configuration changed.
- Managed shell separately found personal Google Cloud SDK 596.0.1 at its
  installed path; version returned 0, credential-store permission denied
  (WinError 5, authenticated metadata query exit 1). Stopped, no attempt to
  relocate/copy credentials, weaken sandbox or use employer resources.
  Owner-run existing CLI path works. Do not build a new execution capability
  merely for the remaining preflight.

**Next owner-only decision:** enable the Organization Policy API solely to
read the two effective policies. This is a scoped service enablement, not
a policy edit or an attempt to override enforcement. The E34 stop on
unapproved prompt remains in force. [Google service reference](https://docs.cloud.google.com/organization-policy/reference/rest)
identifies the API; [nested policy check](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/managing-constraint)
defines acceptable policy results. After explicit owner enablement, confirm
enabled service and repeat only the two previously blocked queries from E34
with exit codes; no repeat metadata check until freshness requires it.
Reject ambiguous/conditional enforcement, unrelated denials or upgrade/
permission prompts. Do not set or delete policy, change IAM, enable paid
billing, provision or retry a VM. No inference from API enablement to
nested KVM admission. S3 remains BLOCKED, S2/S4/S5 BLOCKED, S6/S7 HOLD.
E15/E24, D pin, frozen proposal, both consumed attempts and historical
guards unchanged. No native client, provider/model call, smoke or pilot.

## E36 — Effective nested policy and signed guest manifest (2026-12-18)

**ADAPT** the one-host E31–E35 plan for approval; **HOLD** provisioning
and live execution. Checked cumulative base
`7e94130333e050d2f1df2223da2650a508227c3a` and issue #21. The issue was open
and unassigned, with adjacent evaluation, literature and history work left
in place. Operator explicitly authorized enabling the Organization Policy
API for these reads. Direct observations from the existing personal
Windows CLI, with identifiers and raw logs omitted.

| Command or check | Exit and sanitized result |
| --- | --- |
| `gcloud services enable orgpolicy.googleapis.com --project=$P --quiet` | 0; operation finished successfully. |
| `gcloud services list --enabled --project=$P --filter=config.name=orgpolicy.googleapis.com --format='value(config.name)' --quiet` | 0; `orgpolicy.googleapis.com`. |
| `gcloud org-policies describe compute.managed.disableNestedVirtualization --effective --project=$P --format='json(spec.rules)' --quiet` | First read 1, `SERVICE_DISABLED` shortly after enablement. Retry 0, `{"spec":{"rules":[{"enforce":false}]}}`. |
| `gcloud org-policies describe compute.disableNestedVirtualization --effective --project=$P --format='json(spec.rules)' --quiet` | First read 1, `SERVICE_DISABLED`. Retry 0, `{"spec":{"rules":[{"enforce":false}]}}`. |
| `gcloud compute images describe ubuntu-2404-noble-amd64-v20261217 --project=ubuntu-os-cloud --format='json(name,id,status,architecture)' --quiet` | 0; exact name, ID `5745123394057043663`, `READY`, `X86_64`. |
| Enabled service list as above, filtering for `iap.googleapis.com` | 0; `iap.googleapis.com`. Actual IAP tunnel untested. |
| `gcloud compute <collection> list --project=$P --filter='name~^<private-scope-prefix>' --format='value(name)' --quiet` | 0 for each of instances, disks, addresses, networks, firewall-rules, routes and networks subnets. No matching resources returned. Empty collections may emit a missing-filter-key warning. Recheck scope before provisioning. |

Both effective rules are unconditional and explicitly unenforced, satisfying
the [Google policy check](https://docs.cloud.google.com/compute/docs/instances/nested-virtualization/managing-constraint).
Trial/zone admission, KVM and resource enforcement remain unobserved. E35
metadata evidence was carried forward without repeating the query.

Downloaded Canonical's public [manifest](https://releases.ubuntu.com/24.04.5/SHA256SUMS),
[detached signature](https://releases.ubuntu.com/24.04.5/SHA256SUMS.gpg) and
[official keyring](https://archive.ubuntu.com/ubuntu/project/ubuntu-archive-keyring.gpg)
with HTTPS curl, each exit 0. Actual SHA-256 of the downloaded manifest:
`728064ecf411f4ab702d9c3ca0a938ce672771424c028a1b52b2449f7eb5a068`;
signature: `f9be4b4a527b63f14dde0387edcb7a02ba3ac43d537b1674a5aeae19c6f23827`.
GnuPG 2.4.8 keyring inventory (`--with-colons --fingerprint`, exit 0)
contained exactly the sole [pinned CD image signer](https://documentation.ubuntu.com/security/software-integrity/image-verification/),
`843938DF228D22F7B3742BC0D94AA3F0EFE21092`. In that isolated home,
`gpg --no-autostart --batch --status-fd 1 --verify SHA256SUMS.gpg SHA256SUMS`
exited 0 with `VALIDSIG` matching the full fingerprint. Earlier Git GnuPG
startup in the sandbox failed with `-1073741502`; two `gpgv` keyring path
attempts exited 2. The public-key import wrote the selected key with exit 2
and an agent diagnostic; separate inventory and signature verification
succeeded without relying on the import status or a private key.

The verified manifest has exactly one row for
`ubuntu-24.04.5-live-server-amd64.iso`, with expected SHA-256
`97f3d7ffb032c3eb3b23d2c8be9cc76e60c2c1f2c0146ba5ba9fe01cafae0fd8`.
The ISO has not been downloaded or hashed. Verify actual bytes during
approved acquisition before use. Package and installed-runtime inventories
must be recorded before any qualification.

Prepared one private owner-review plan for the exact resource scope,
commands, package/source provenance, isolated acquisition, acceptance and
independent cleanup. It requests one Standard N2 L1 in us-east1-b with one
64 GiB auto-delete balanced boot disk, dedicated VPC/subnet/IAP-only TCP 22,
no attached identity, acquisition-only ephemeral IPv4 and an absolute UTC
DELETE deadline within four hours. One disconnected L2, E15/E24 limits and
existing recorder/watchdog/controller, with no replay. The E32 price basis
is approximately USD 0.83 plus incidentals; proposed USD 5 envelope is not
a metered hard cap. Names and raw receipts remain private. Next decision
is owner approval of that one exact infrastructure plan and spend envelope.
API enablement was the only cloud mutation. S2–S5 BLOCKED and S6/S7 HOLD.

## E37 — Approved L1 preflight and offline acquisition (2026-12-18)

Owner approved the E36 private one-attempt plan and USD 5 operational
envelope. Tested source base `1ab594d375d073e32c9e9ab1c2a6af389a7c6696`.
Read-only scoped inventories were empty and the pinned image and eligible
zone readback succeeded; billing link was present. No account, policy,
IAM or billing changes were made. Network, subnet, IAP-only firewall and
single Standard instance create commands each exited 0. Exact resource
IDs and receipts retained privately. Instance readback verified the exact
image ID, auto-delete 64 GiB balanced boot disk, VM type, no service
account, no reservation, no automatic restart, TERMINATE on maintenance,
and definitive configured and effective UTC expiry with DELETE inside
four hours of the first mutation. The first validation exited 1 because
it looked for the effective time under `scheduling`. Corrected the
read-only field path to `resourceStatus.scheduling.terminationTimestamp`;
the full readback exited 0. Actual GCE VM admission observed once.

IAP forwarded SSH and the Git OpenSSH ED25519 scan matched the
authenticated VM serial fingerprint. The Windows scanner first exited 2
with a KEX compatibility error; the successful scan deduplicated only
matching ED25519 records and used strict host-key checking. SSH health
probe exited 0. Host kernel `7.0.0-1021-gcp`, x86_64, VMX and
`/dev/kvm` observed. This verifies GCE host admission, never experimental
model provider admission.

APT used the Ubuntu Noble, Noble Updates and Noble Security signed
repositories over HTTPS without redirects or additional sources. Plan,
download-only, package hash checks and install with `--no-download
--no-install-recommends` exited 0. The 68 downloaded packages, versions
and signed index receipts were inventoried. Installed host inventory
SHA-256 `69177c38792149d701c65b49ac058181379f4bfc4106f32b94e0b6ef406d660e`;
cached .deb hash manifest SHA-256
`41c96fb958e3041ee5de68b7556fb5d9f47667e5eab4699589397158c257d8cc`.
QEMU `1:8.2.2+ds-0ubuntu1.20`, libvirt `10.0.0-2ubuntu8.20`, virtinst
`1:4.1.0-3ubuntu0.1`, xorriso `1:1.5.6-1.1ubuntu3`. Actual
`KVM_GET_API_VERSION` ioctl `0xae00` as the libvirt QEMU user returned
12. After acquisition, `MemAvailable` was 15,508,276 KiB and the actual
guest store had 58,404,933,632 bytes available. No swap, systemd PID 1 and
cgroup v2 verified; no active libvirt networks.

Canonical's downloaded detached signature verified as the pinned sole
CD key. `sha256sum -c` returned 0 for the downloaded L2 ISO; measured
`97f3d7ffb032c3eb3b23d2c8be9cc76e60c2c1f2c0146ba5ba9fe01cafae0fd8`,
matching the verified E36 manifest. Acquisition complete. Removing the
ephemeral external address exited 0, independent VM readback found no
public access config or attached service account, and new SSH over IAP
exited 0. L2 boot, actual KVM backend, aggregate limits, teardown and
cloud deletion still pending at this milestone. S2–S5 BLOCKED; S6/S7
HOLD. No experimental execution.

## E38 — Disconnected installed guest and abnormal teardown (2026-12-18)

Existing E36 source commit `1ab594d375d073e32c9e9ab1c2a6af389a7c6696`
was used for the allowlisted `runner.py`, `preflight.py`,
`toy_controller.py` and `phase_journal.py`; each exact Git blob matched the
private approved LF hash inventory. Only inert probes were staged. On
the E37 L1, `qemu-img create -f qcow2 -o preallocation=full ... 16G`
and the offline `virt-install --print-xml` device precheck exited 0.
The verified ISO copy matched E37. `virt-install --wait 0` under the
existing bounded process helper exited 0, with one consumed installation
reservation. Installation ended in an independently observed
`shut off (shutdown)`. Actual QMP `query-kvm` returned
`{"enabled":true,"present":true}`. A separate IAP observer found no
virtual interfaces. The same guest domain/disk was used for all phases.

Two first-boot findings were preserved and retired conclusively. The
disconnected guest waited on network-online and cloud-init; it missed
the observer window, and the original supervisor reached its unchanged
deadline and destroyed the guest. Its reservation rejected a duplicate.
Offline masking of the wait-online helper and disabling cloud-init after
installation corrected the disconnected boot path, with no change to
network access. The next first-boot report exited 3: read-only inspection
after confirmed shutdown found two empty authorized-key files and
guest-generated SSH host keys despite openssh-server being absent. No
key material was read or copied. Removed only those artifacts from the
same powered-off disk and verified absence. Retired the failing
reservation and verified duplicate refusal. Neither failed run was
replayed; fresh reservations were bound to materially corrected inputs.

The corrected installed guest boot report verified loopback only, no
routes, no host shares, no worker credentials or agent, systemd PID 1,
cgroup v2 and no swap. Guest kernel `6.8.0-139-generic`, systemd
`255.4-1ubuntu8.17`, 475 package inventory rows, SHA-256
`6d17381b193932a23eb593f6c23db62c3ca36f1fbd517154a85e9e49cc6f3aec`
matched the independent read-only installed disk inventory. QMP confirmed
4 GiB base RAM and zero plugged RAM; libvirt observed two active vCPUs,
no NIC, share, passthrough, guest agent channel or graphics.
Host remaining memory 14,819,468 KiB and guest store free
37,139,771,392 bytes exceeded E15 post-allocation floors.

The first process-membership observer exited 2 because the libvirt
emulator cgroup is threaded. Checked the live original reservation in
`cgroup.threads` while retaining the supervisor's `cgroup.procs` check.
The independent observer then killed the systemd supervising leader
with SIGKILL. It recorded signal 9, exact guest destroyed, QEMU and
supervisor PIDs absent, both cgroups and QEMU scope absent, no PID file
or inventoried runtime sockets, retired reservation and duplicate
refusal. No restart was needed to correct that observer. The independent
observer and abnormal teardown exited 0. Scope is E24 inert guest
lifecycle only. Aggregate E15 limits and cloud deletion are separate
pending observations. S2–S5 BLOCKED; S6/S7 HOLD.

## E39 — Aggregate limits and complete temporary cleanup (2026-12-18)

**QUALIFIED** the E15/E24 offline infrastructure slice on the exact E37–E38
host/guest and input revisions. Tested harness source commit
`1ab594d375d073e32c9e9ab1c2a6af389a7c6696`. Inert host source Git blob
SHA-256 pins:

```text
7c9056e4a5e6a3d36963d3510a61386c180a4e5dc0b1f58309fced949cdd7f09 phase_journal.py
c238985e5dc2cec22f20a2c30d8cc3cc0f4d105b6ff0cc2c37f1f2a1c819af63 preflight.py
aee47f5a77d6110881b0f820e0e9dbc8865a6d9bc40b6b2f38f7b519dcd5bb30 runner.py
5c390e2f2a0ae3445eb7dcbdf35305ca835f06850290df04bad9a39a339b70cd toy_controller.py
```

The first separate resource reservation proved read-only media and the
installed guest boot checks, then failed before its positive payload:
`systemd-run` used `./worker.py` with the manager's root working directory;
guest unit exit 2. The error handler tried to unmount its own working
directory and exited 32. ACPI shutdown exited 0, read-only journal
inspection confirmed the failures, and the original outer observer
exited 1 because the guest was already down. Independent cleanup and
duplicate refusal were recorded before the new reservation. Resolved
the pinned script path to an absolute directory, left that directory
before unmounting, collected actual `systemd-run --wait` exit status,
and observed mount absence with `findmnt --mountpoint` instead of
requiring the empty mountpoint directory to be absent. No safeguard
or limit changed. The E38 lifecycle reservation was not repeated.

The corrected source bytes: worker
`161d1a0631c5c99efba6c5eb701541e0ed0b0ffe8f2ba902485918405ec646b3`,
controller
`15f82fcccceaa35c31e20dbdb968a3156b363cf18a8b68528ad8d8ba3e2ddf81`,
read-only resource ISO
`230c33d97a183f6ead477ace01193934498033b6f6ddbaefc379abb7c43eb778`.
Guest resource media was inspected read-only and hash-verified both
outside and inside L2. Exact transcripts and source copies stay private.

For each case, the trusted observer verified service cgroup membership
and `cpu.max=25000 100000`, `memory.max=67108864`,
`memory.swap.max=0` and `pids.max=8` before reading outcomes. Commands
used `systemd-run --wait --service-type=exec` with an unprivileged
worker, 10-second RuntimeMaxSec, KillMode=control-group, no delegation,
no capabilities, NoNewPrivileges, protected/read-only base and private
tmpfs mounted with `size=64K,nr_inodes=32,noswap`. Guest swap list was
empty. The observer verified the live mount, the worker independently
read its byte/inode limits, and attempts to write outside its scratch
path were denied. Each worker returned 0 and its PID/cgroup and mount
were absent afterward.

| Probe | Observed result |
| --- | --- |
| Under-limit | Small memory and file writes completed. |
| CPU | `cpu.stat nr_throttled` increased from 1 to 16. Bandwidth limit observed. |
| Memory | Touched 96 MiB request; child received SIGKILL and `memory.events oom_kill` increased from 0 to 1. |
| PID | Bounded fork attempts received EAGAIN; `pids.events max` increased from 0 to 5. |
| Bytes | Fixed 8 KiB writes reached ENOSPC with no free blocks and free inodes remaining. |
| Inodes | Empty-file creation reached ENOSPC with no free inodes and free blocks remaining. |

Resource phase including its independent guest process/cgroup teardown
exited 0. Guest cleanup first exited 5 on an already-disarmed transient
timer. Verified it inactive, undefined the exact guest, verified its
process, runtime sockets absent, and removed the
temporary guest disk and read-only media; cleanup exited 0.

From the personal Windows CLI, `gcloud compute instances delete`,
`firewall-rules delete`, `networks subnets delete` and `networks delete`
each exited 0 against the exact recorded identities. The boot disk was
independently absent via auto-delete. Separate fresh `gcloud compute
<collection> list --format='json(name,id,network,sourceDisk,users)'`
commands each exited 0, with zero matching instances, disks, addresses,
snapshots, firewall rules, networks, routes, subnets and routers.
The IAP listener and local ephemeral SSH key files were absent. Cleanup
was verified directly, before the automatic deadline. The entire cloud
window through independent inventory was under 31 minutes. At E32
undiscounted rates, 31 minutes of compute, disk and IPv4 is about USD 0.11
before incidentals; actual metered cost was unavailable at handoff.

No infrastructure objective remains open within this E15/E24 slice.
Do not generalize these limits to study workload sizing or infer model
provider admission. S3 still requires its separate common authenticated
runtime, context isolation and grading evidence; S2, S4 and S5 remain
blocked and S6/S7 remain on HOLD. No native client, experimental turn,
smoke, pilot, or historical attempt replay. Frozen preregistration,
proposal, original D pin and launch guards were preserved.

## E40 — Offline four-arm context readback (2026-12-18)

**QUALIFIED** local byte staging only against
`391d88044200044dbd03876ce9eb1fc73d5baa30`. Existing `runner.stage_r001`,
`safe_files` and clean Git environment helpers were used on Windows with
Python 3.14.11. The local one-off command
`<existing-python> egca-context-audit-e40.py` exited 0. Audit source
SHA-256 `264813102b265b766a062370e6689d6bdcb99389d1a71769c2480a6cfea5972b`.
It uses fixed Git pins and creates then removes one temporary directory;
it is not an adapter, production gate, or dispatch command.

Four fresh workspaces and mock private homes were exported. The checked
common R-001 neutral four-file baseline commit was
`edd892384c0f6e8258b713181b1a39dc5bbaf3fc`, with exact inventory and no
Git remotes in each workspace. Read-back task bytes matched SHA-256
`c7871b18e36f9d4df54b367d49b1a1322076b5eba733120bd25a88e0b7afdbc1`.
A held an empty suffix. B–D suffixes were extracted independently from
the raw preregistration and matched the frozen proposal text and hashes.
Compared all 13 raw Git blobs of original D
`20718957c333dcde9ddf0dbdb0dd36d7c73c9072` by object ID, size and
SHA-256 with the fingerprint and proposal. D alone contained those
files; A–C contained none. The audit detected and refused a D file in C,
a CRLF conversion of D's SKILL.md and the B suffix in A. These are
negative controls for the offline audit and do not exercise a live
launch guard. All scratch paths were absent afterward.

The first audit exited 1 with `fixture_source_drift` when it passed the
amended task prompt to the baseline fixture verifier, which checks its
pre-amendment provenance. A direct upstream-object lookup in the
cumulative clone also failed (Git exit 128). The final audit verifies the
amended bytes against the frozen prompt hash and verifies that reversing
its one recorded filename change yields the frozen original hash. This
does not claim a new independent retrieval of the upstream source. No
fixture or production helper was changed.

The [E39 boundary](#e39--aggregate-limits-and-complete-temporary-cleanup-2026-12-18)
and the existing static grader handoff evidence carry forward. This
audit does not observe native input delivery, skills discovery, global
instruction exclusion, authenticated worker/tool isolation, or isolated
grader execution. S3 remains BLOCKED. The next useful S3 check is an
independent review of the exact worker/context/evaluator boundary and
the evidence it could collect before any authorized turn. Continue
grader discrimination through the existing evaluation branch and
keep R-001 instrumentation-only and R-005 calibration-only. No
provisioning, native launch, provider call, model turn, or smoke/pilot.

### Next S3 decision

The prospective E6 context row still specifies an ephemeral thread.
E10 shows why that does not meet its full-history receipt requirement
on the reviewed client. The [v0.154.0 thread implementation](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server/src/request_processors/thread_processor.rs)
refuses ephemeral includeTurns and turns/list. E12/E14 supply a candidate
and synthetic evidence only. Recommend selecting one new non-ephemeral
paginated thread per arm in an isolated disposable store for future S3
planning. Require an independently verified fresh store and exactly one
complete reconciled turn, bounded readback, no access from tools or the
grader, no reuse/resume/fallback, and independent destruction after
sanitized receipt. Keep the current hold if exact runtime/store support
cannot be demonstrated. If ephemeral-only storage is required, defer
until a compatible full-history mechanism is independently shown.
This is an owner decision on the proposed evidence and retention
contract. It authorizes no native launch or cloud provisioning.

## E41 — Owner adopts private disposable paginated history (2026-12-19)

**ADOPT for prospective S3 design. HOLD live execution.** The owner
accepted the E12/E14 alternative at base
`728ab80e8776e257210efd4c5baf0950de3a8c31`. This supersedes only E6's
ephemeral-thread assumption. E6's scientific and isolation requirements
remain in force. E10's ephemeral full-history refusal remains a negative
finding. This decision grants no provisioning, runtime launch, native
client or provider access, smoke, pilot or execution authorization.

Use one fresh private native store, one non-ephemeral paginated thread
and one turn per arm, with the same instrumentation across A–D. After
the matching acknowledgment and correlated terminal event, use the
existing reconciliation adapter for one bounded full-history readback.
Independently reconcile the one complete stored turn and item inventory
against correlated local telemetry. A missing, partial, conflicting,
oversized, late, or otherwise ambiguous receipt fails closed. No
cross-arm reuse, external database, custom hook, second launcher,
polling, fallback, repair, or replay. A fresh local store does not
establish provider admission. Independently verify destruction of each
store and its worker boundary.

Carry forward E12/E14's exact synthetic reconciliation and supervisor
results, E39's offline infrastructure bounds and cleanup, and E40's
static context readback, each within its demonstrated scope. Repeat a
qualified check only if a material change invalidates its evidence.
Remaining S3 qualification is source-pinned native schema translation,
actual worker/store/context/grader isolation, runtime identity and
resource configuration, and independent cleanup. Actual native turn
fidelity is observed only within the existing proposed instrumentation
smoke, under separate authorization. No additional diagnostic model
turn.

S2–S5 remain BLOCKED and S6/S7 remain HOLD. The preregistration, frozen
treatments, original D, proposed smoke manifest, both historical consumed
attempts and launch guards are preserved. This milestone records a
design decision and performs no new runtime qualification.

## E42 — Pinned native schema translation review (2026-12-19)

**ADAPT the translation design; S3 remains BLOCKED. HOLD live.** Reviewed
EGCA `b2f1343bc5734b6d4d712cc89db491c737b104df` against
[Codex rust-v0.154.0](https://github.com/openai/codex/tree/6b9826e3aa83b1a5947db50f4332cb9c65f1b340).
The annotated tag peeled to `6b9826e3aa83b1a5947db50f4332cb9c65f1b340`
via `git ls-remote`. Acquired public source and schema files by that
commit and matched their exact Git blob hashes to its tree. Key pins:
`thread_processor.rs` `9e28aef7b22ab9e1caf650c64d8910bd2c0caec8`,
`bespoke_event_handling.rs` `2d3ff975f3069962544e343ff82771bd1548362d`,
`ThreadStartResponse.json` `0a9cc8b2aba949e38402a197cb8d5b8d9c4d7c98`,
`ThreadTurnsListResponse.json` `c8d1dd03548cad35ad9abbca850c87198615e621`,
`ItemCompletedNotification.json` `f3caf84e969836edf66925346fadca3cd3754e03`,
and `ThreadTokenUsageUpdatedNotification.json`
`ff2cac5899a37af1ea2a2c1b5b2c798d922fd50b`.

| Surface | Pinned source versus existing synthetic seam | Translation disposition |
| --- | --- | --- |
| Initialize and thread start | Native initialize includes home and platform fields. Native thread-start reply contains thread, effective model/provider/cwd, approval, reviewer, sandbox and additional fields. Source sends a separate correlated thread/started notification after the response. Rust marks explicit historyMode experimental and the standard generated request schema omits it. | Validate runtime metadata and exact effective settings before projecting the minimal snapshot. Review experimental negotiation in the pinned binding; explicitly request non-ephemeral paginated history and require the returned mode and empty turn array. Bind one expected thread/started to that startup; an unrecognized notification or server request is not ignored. A reported empty array is not independent proof of a fresh private store. |
| Acknowledgment and terminal | Native turn structures have itemsView, error, and optional nullable timing. The fake acknowledgment and started paths require only id/items/status. Terminal sources can supply summary or notLoaded; neither is independent inventory. | Separately validate types, identity, status, timing and view on native frames. Project correlation fields only after validation and retain summary/timing for cross-check. Keep failed/interrupted or ambiguous outcomes in their appropriate refusal or failure classes. Never synthesize acknowledgments or successful exits. |
| Items and notifications | Item lifecycle notifications require startedAtMs or completedAtMs. Native messages carry phase and other optional metadata; userMessage and reasoning are recognized item variants. Paginated source stores canonical completed items, not just counted tools. Diff/plan and reasoning-delta notifications also exist; the schema does not establish that every variant is emitted by the proposed profile. | Validate known envelopes and retain item timestamps separately from item payloads. Use the same explicit, loss-aware normalization on stream and stored items. Compare the complete validated item inventories before calculating metrics. Preserve ID/type and canonical digest for supported non-tool items, bind the user item to the declared input, and keep payloads private. Unreviewed item types, requests and unexpected events refuse; do not silently filter them out to obtain an inventory match. |
| Token usage and zero-tool turns | Native tokenUsage includes nullable modelContextWindow alongside last and total. Existing parser insists on exactly last/total. Existing finish also rejects a completed turn with zero tools despite a correlated message and usage. | Validate context-window metadata separately before projecting counters. Preserve native counters and explicit missingness, without deriving provider acceptance or counts. Settle zero-tool outcome handling prospectively under the preregistration and verify it before smoke. Do not force a tool call or silently exclude a completed arm. |
| One full-history readback | Existing request fits the pinned schema: thread/turns/list, limit 2, ascending, full, no cursor. The server hydrates item pages internally. Local projection upserts duplicate item IDs, so history alone cannot establish exactly-once events. | Reuse E12/E14: one matching RPC response, exactly one matching completed full turn, no forward continuation, and independent whole-inventory/digest reconciliation with the strict stream collector. Retain duplicate detection in the observed stream, existing time/byte/frame limits, and independent teardown. A schema or source inspection cannot establish store readiness, flush visibility after terminal, or one-read completeness on the installed runtime. Refuse without polling, fallback, repair, or replay. |

Targeted source-field comparisons and seven schema-delta witnesses against
existing pure seams ran once with `<existing-python> -B schema-witness-e42.py`,
exit 0. Local audit script SHA-256
`8f0a8381fb178baaefe22fe506d83b56621947c91f34a6c3e736b26bd726c6b7`. Expected refusals: both item timestamp
envelopes, native message phase after envelope projection, user item,
reasoning item, usage context window, and a completed zero-tool case.
The positive check verified the one-read request fields and the fresh
paginated snapshot projection. These are source comparisons and
synthetic delta witnesses, not full JSON Schema conformance tests or
native receipts. E12/E14 suites were not repeated, and no implementation
or launch guard changed.

Continue with the smallest strict translation seam around the existing
adapter, tested with source-derived offline fixtures and reviewed
against the frozen failure handling. Actual runtime identity,
worker/store/context/grader isolation, resource configuration and
independent cleanup remain open. Actual native turn fidelity belongs
only to the proposed instrumentation smoke under separate authorization.
No native launch, cloud provisioning, model access, or provider call.
S2–S5 remain BLOCKED; S6/S7 stay HOLD.
