# Four-arm readiness package: prepared, not dispatchable

Prepared after the offline Linux lifecycle rehearsal, from research branch
b6472c22d97d2d0945604655321cbbe1d83d3ee9. Canonical tracker is
[issue #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21).
This note reconciles historical evidence; it is not an executable manifest,
new authorization, study result or a claim that smoke is ready.

## Immutable contract and pins

| Item | Verified reference and consequence |
| --- | --- |
| Governing protocol | 3c14bd949e84116b1792d8ad08a15701fe0da1c6, research/egca-self-ablation-preregistration.md; raw Git SHA-256 fcd04d3671bedb18b33605cd5e1a7be5800a4be83c6a5f6ad75f1197fbc32755 |
| Historical proposed manifest | proposed-smoke.json SHA-256 e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba; checksum and proposal unchanged; runnable=false |
| Fixture provenance | Ponytail 6b108eb92c12b4556c5d061483b149546b1ed409; R-001 synthetic S2 is instrumentation-only and excluded from confirmatory corpus; R-005 remains calibration-only |
| Governing D | 20718957c333dcde9ddf0dbdb0dd36d7c73c9072; SKILL blob eb142dedb09e7aece5eac6ced05ff54d5b43b08e; raw LF SHA-256 29e6070159f80384ec0b0dbf142c615f8fedd31e0b8329536fff3d2597759c34 |
| D byte convention | Historical CRLF transform SHA-256 2feec5403518846a52f7caad355c48dfc8508df8a2473b7c6ff6b41ae437f89e; exact future staging still must be checked |
| Unapproved substitution field | Proposal records 4e10baf229dbb2648d358c3a4bd320b89cdcc1b9 as proposed_substitution, with approval null. Do not treat it as governing. Independently checked all 13 proposal package hashes match the governing-D fingerprint; the ambiguous historical field is not permission to substitute |
| Runtime | Historical pinned Linux CLI 0.154.0 digest 3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022. Not rehashed or launched here. Future actual OS/dependency/CLI/config/tool profile digests must be frozen and refreshed |

A is ordinary behavior; B is the exact concise gate; C is the exact six-step
EGCA-Lite instruction; D is the actual governing skill, including applicability.
Retain proposal treatment hashes and common task/baseline bytes. All arms need
identical model, effort, tools, permissions, network and timeout policy, with fresh
isolated contexts and D-only skill exposure. The historical order B,C,A,D comes
from sorting SHA256(seed + ':' + arm), seed self-ablation-proposed-smoke-v1.
Do not silently refreeze the historic proposal with current helper hashes. Prepare
a separately reviewed future manifest only after unresolved inputs are resolved.

## Planning ceiling, not quota or spending evidence

The proposed instrumentation smoke is at most four serial runs, one per arm,
600 seconds agent time each: **40 minutes agent wall time maximum**, plus setup,
capture and independent human review. A separate 60-second evaluator cap per run
adds at most four minutes if one evaluator invocation is made per run; setup,
calibration and reviewer time have no verified total estimate. Zero automatic
controller retries; no borrowing the toy-only built-in-recovery decision as a
study retry policy. Manual intervention invalidates smoke fidelity.

Prior planning assumption per run: 20k-80k input plus 2k-10k output = 22k-90k;
four runs total **88k-360k input-plus-output tokens**. This is not a measured
forecast or enforceable token cap. Cached input is a subset, not additional tokens;
reasoning is reported separately only when exposed and not already counted.
No subscription percentage-to-token conversion exists. A 60-second toy outcome
cannot establish quota sufficiency for this four-run block.

A four-run smoke would qualify instrumentation only, never effectiveness. The
preregistered pilot requires at least eight separate tasks; a 48-run allocation
is not frozen or authorized. Confirmatory minimum is 24 tasks x 4 arms x 5 repeats
= 480 runs, with repetition choice prospectively powered from pilot variance;
20 repeats gives 1920 for 24 tasks. These counts are not approved work or a
basis for extrapolating a spending authorization.

## Remaining gates and informed decision

- **Live telemetry unresolved.** Both unrelated toy attempts are consumed. The
  instrumented one flushed a turn but lacked acknowledgment/outcome; provider
  admission/inference remains unknown. No raw captures were reread. Fake lifecycle
  receipts establish local correlation/refusal/cleanup behavior only. Native token,
  tool, terminal and actual instruction-context fidelity still need separately
  reviewed qualification; no retry or additional toy dispatch is authorized here.
- **Model identity unresolved for the study.** gpt-6-astra is an observed candidate
  alias, not an immutable snapshot. Medium effort/standard service were toy-only
  settings. A prospective common model/effort/speed and drift policy, including
  informed acceptance if only a time-bounded catalog alias is available, remains
  necessary. Never infer immutable weights from a stable name or silently substitute.
- **Authenticated runtime and grading.** Refresh exact worker/credential/tool-network/
  integration/context isolation and runtime/image pins. The current Linux check
  covers PID/network namespaces, fake pipes and an inert relay; it does not qualify
  the production proxy, credential boundary or generated-code execution. Prior
  static two-container canaries and checked artifact handoff remain limited evidence.
  Only classified, inventoried products may cross to a separately isolated grader.
- **Billing policy is observation-based.** The superseding owner decision permits
  zero_credit_observation_v1; a missing provider-enforced switch alone is not a hold.
  Require fresh account-matched ChatGPT-only routing, explicit numeric zero spendable
  credits, auto-reload off and sufficient declared included headroom pre/post, bound
  to actual execution. Unknown/stale/changed/positive values stop. Paid fallback stays
  unavailable/unverified, not falsely off. Shared-account races remain; these are not
  spending caps. No current allowance or reload evidence was collected here. Toy-only
  15%-used thresholds are not a four-run quota guarantee or an approved study gate.
- **Human review and neutrality.** Two independent blinded human reviewers must be
  available and trained on the frozen six dimensions and 1-5 anchors. Retain raw
  ratings, uncertainty, missingness and separate arm guesses; preserve S5 suppression
  flags when applicable. Synthetic packet/archive/form tests do not prove human
  blinding. Confirm prior-output absence and cross-study identity before any reuse
  or administrative D substitution; unresolved neutrality/classification questions
  stay blocking. Do not remove genuine product documentation to conceal an arm.
- **Explicit final authorization.** Present the exact future manifest, refreshed
  evidence, residual alias/billing/isolation/blinding risks, stop rules, time/token
  estimates and execution window for informed review. This offline approval is not
  smoke, pilot, model, recruitment or paid-use approval. The study launch command
  remains unconditionally disabled and consumed reservations remain unchanged.

Recommended next action: independent review of this offline seam and reconciliation,
then decide the narrowly scoped live telemetry/model policy work, if any, before
considering a new dispatch. Do not jump from passing fake tests to four-arm execution.
Preserve preregistered C-D primary comparison, margins, six-dimension composite,
clustered analysis and multiplicity rules; no methodology change follows here.

Prospective next decision (not dispatch approval):
[common study settings and distinct telemetry evidence](COMMON-SETTINGS-DECISION.md).

## Prospective study-relevant qualification — owner decision 2026-12-16

**ADAPT: retire the proposed unrelated exact-marker diagnostic. HOLD all live
execution.** Owner agreed to retire it and define the smallest defensible
study-relevant contract offline. This is a prospective decision about the
qualification strategy, not a change to the research hypotheses, treatment
bytes, frozen smoke proposal, safeguards, prior outcomes, or launch authority.
See [retired diagnostic §7](NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md#7-pinned-native-tool-control-feasibility--2026-12-16).
Neither an exact marker nor a tool-free turn is now a separate prerequisite.
The *evidence* previously sought (actual native local acknowledgment, correlated
tool/usage/terminal fidelity, context fidelity, clean teardown) remains required.
No retry to prove provider admission; no such local proof exists.

### 1. Minimal architecture and transport evidence decision

Use the existing controller/worker/grader separation and the one study runner's
disabled `launch` seam. Reuse `runner.bounded_process`, the existing private
`PhaseJournal`, `PendingRecorder`/strict decoder and ack diagnostics, fixed
controller-relay design, staged fixtures, inventory/capture, independent
`handoff` and reviewer packet. Do not instantiate or redirect either historical
toy path, duplicate launchers, build a custom tool, install a hook, or unlock
the study launcher in this contract. The marker-only `toy_native_adapter`
success validator and read-only tool profile cannot score a coding task.
Review a future narrow study adapter for ordinary native command/edit/test
items at the same existing app-server protocol seam. Derive only actually
supported notification shapes from the pinned release; do not accept arbitrary
method names or reuse marker-only event count/usage assumptions.

A simpler `codex exec --json` candidate was investigated, not adopted as
authoritative evidence. Official openai/codex tagged source `rust-v0.154.0`:

- [exec_events.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/exec/src/exec_events.rs)
  blob `30df7f176a02c5283405a70fac2d5ef9acdcb66e`: thread.started contains
  thread ID, turn.started is empty, and turn.completed has usage but no turn ID.
  The native field is reasoning_output_tokens, not reasoning_tokens.
- [event_processor_with_jsonl_output.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/exec/src/event_processor_with_jsonl_output.rs)
  blob `488cbc52e9ca31cea1203fb8ba923af50e2b39df`: lines 117–129 default
  usage if no prior usage notification; lines 503–532 use the last total at
  completion. Thus a projected all-zero usage object is not independent proof
  of observation. [exec/src/lib.rs](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/exec/src/lib.rs)
  blob `c7c54fe8339c67c4287e10c2deb1bda45d6d5434` internally awaits TurnStartResponse
  (lines 1135–1176) and filters turn/thread notifications (lines 1600–1640);
  the projection does not expose that acknowledgment or retain its binding.
- Direct [TurnStartResponse](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server-protocol/schema/json/v2/TurnStartResponse.json)
  blob `95523694804b1aff90a733ed896475645ef517cb`,
  [ThreadStartResponse](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server-protocol/schema/json/v2/ThreadStartResponse.json)
  `0a9cc8b2aba949e38402a197cb8d5b8d9c4d7c98`,
  [ThreadTokenUsageUpdatedNotification](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server-protocol/schema/json/v2/ThreadTokenUsageUpdatedNotification.json)
  `ff2cac5899a37af1ea2a2c1b5b2c798d922fd50b`,
  [TurnCompletedNotification](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server-protocol/schema/json/v2/TurnCompletedNotification.json)
  `7db8c18c82325feee77876ed7172dae8125a4cd5`, and
  [ItemCompletedNotification](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server-protocol/schema/json/v2/ItemCompletedNotification.json)
  `f3caf84e969836edf66925346fadca3cd3754e03` supply raw correlated fields.
  These are source/schema facts, not verification of future installed bytes or
  actual model-facing requests.

Decision: **reuse app-server correlation, reject CLI JSONL alone for the
authoritative receipt**; existing CLI parser and simulations stay useful for
synthetic instrumentation, not native qualification. No second launcher,
extra model turn or provider-admission channel is needed.

### 2. Pre-turn qualification (no inference)

| Requirement | Acceptance and necessary evidence |
| --- | --- |
| Exact identity and common settings | Separate prospective source/runtime/OS/kernel/client/helper/config/dependency/proxy/tool profile digests; actual installed bytes, version and strict config checked, no symlinks or unresolved pin. One common model/effort/tier, same settings/tools across A–D, explicit no fallback. Candidate gpt-6-astra/medium/default, 60-minute block, built-in recovery only within same cap require distinct prospective acceptance and fresh catalog. An alias is not a snapshot; absent immutable ID stays null, never fabricate. |
| Context and fixture | Fresh disposable worker/home/workspace and one fresh private native store and non-ephemeral paginated thread per arm under [E41](evidence/study-adapter-offline-20261216.md#e41--owner-adopts-private-disposable-paginated-history-2026-12-19). Stage exact allowlisted R-001 neutral four-file baseline and frozen prompt and treatment suffix, D alone exact governing skill package and invocation; A–C no EGCA/treatment/global skills. No study history, hidden tests, references, prior outputs, user-global memories/hooks, external integrations or grader mounts. Verify exact staged bytes, independent treatment canary and native effective inventory/instruction-source readback where supported; don't claim remote request context from local settings alone. |
| Resource containment | Dedicated personal Linux, root-private controller and distinct unprivileged worker, workspace-write only in bounded fresh workspace plus separately reviewed ephemeral client-state paths inaccessible to tool commands where required; no host interop/mount, company credentials, tool access to auth/receipt FDs, controller/relay/proxy, grader, prior state, higher-trust paths, sockets or external network, no escalation, no policy overrides, never/user approvals. Native authenticated controller route is the sole fixed allowlisted egress. Skills/integrations exact common inventory except D. Actual owning-context positive and negative canaries for read/write, live synthetic credential/relay/host/grader/prior-run targets, network and cleanup must pass on actual pinned runtime; stale/inert/static toy receipts do not qualify changed tool profile. Generated code never executes on ordinary host. |
| Bounds and refusal | Same 600-second whole-process success budget per arm as a conservative prospective ceiling within historical 600s agent cap; monotonic deadline starts before process creation, includes startup, one submission, capture, clean exit, EOF and independent teardown. Emergency bounded kill/reap after deadline is containment, never success. Limit CPU/memory/disk/process count, per-frame size, total frames and capture bytes using exact reviewed finite values and enforce at write/read boundary. Candidate for fake review only: 1 MiB frame, 10,000 inbound frames, 32 MiB raw capture per stream; predeclare actual resource/image caps before approval. No unlimited allocations, silent truncation or idle extensions. Verify held stdout, real stalled fake tree, normal-exit orphan, relay absence, expiry even on zero exit, oversized frames/notification floods/capture overflow. |
| Binding and no replay | Independent controller verifies authoritative evidence and future manifest, fixed fresh identity per planned arm, exclusive durable reservation only after separate authorization. Record write intent then local flush then matching RPC ack/server turn ID; buffered early metadata only binds after matching reply. Any ambiguous reservation/write consumes; never reconnect, resume, automatically retry/replay or replace run. Separate sanitized refusal/unknown from valid task failure. Native internal transport recovery, if accepted, is not controller retry or a provider request count proof. |
| Grader and reviewer boundary | Reuse existing stopped-worker capture and separately retained inventory, independent classification, checked handoff; actual malicious-file/link/path/size/metadata/Git trust and route separation qualify before grading arbitrary code. Grader fresh disposable, no account/provider/worker/audit access, no external network, pinned dependencies and hidden tests, read-only product plus scoped writable scratch; candidate 60s evaluator cap and finite resources. Only classified product bytes enter; receipts verify source/destination hash, immutable product and teardown. Preserve all refs/commits privately for fidelity, score checked-out final tree only. Neutral reviewer packet/archive, independent product/process classification, original genuine product docs, no arm hints/raw logs/private grader inputs. Two trained independent blind reviewers; no automatically assigned quality score. |

Source route/credential staging, FD ownership, image/mount and capture checks
must withstand actual boundary negatives (including alternative native tool
paths and shell constructs) rather than only a prefix rule or a happy-path
sandbox test. Do not grant arbitrary host command access; only task-relevant
sandboxed native operations with resource confinement. Reject unexpected
approval, external tool, route, profile or inventory drift. This is **different
from and not a relaxation of the historical toy guard**: the toy remains
closed and its exact command requirement is never waived to run it.

Under E41, use identical history instrumentation across A–D. Each arm
has one newly created store, thread and turn. After matching acknowledgment
and a correlated terminal event, use the existing E12/E14 reconciliation
adapter for a single bounded full-history readback. Reconcile the complete
stored turn and item inventory against correlated local telemetry. Fail
closed on missing, late, ambiguous or conflicting evidence. Verify store
and worker destruction independently. No shared store, external database,
custom hook, second launcher, polling, fallback, repair, or replay.
Reuse qualified evidence unless a material change invalidates it.

### 3. Native fidelity observation and final receipt

A future separately approved four-arm instrumentation smoke is the earliest
candidate for study-relevant live observation, **not authorized here**.
Avoid an additional unrelated turn. No circular proof: before that
authorization, require all non-inference prerequisites and independent
review of exact adapter/fake delta, deployment pins, model/billing/reviewer
evidence and manifest; actual live fidelity is then explicitly UNOBSERVED,
not marked verified by preflight. A prospective two-stage decision must be
separately approved: permit only the approved first planned arm of the
planned serial block after fresh prerequisites, inspect the complete native
receipt and independent cleanup, then proceed to the next planned arm only
under the same manifest/authorization/window and fresh receipts. Any gap stops
the block, retains partial attempt, and never substitutes another run.
Existing `preflight.PREREQUISITES` requires live_telemetry_qualification and
the alias schema requires snapshot; these historical synthetic checks and
hard-disabled launch guard stay unchanged. Future reviewed study-specific
pre-run vs post-run criteria are required; no fabricated verified booleans
or schema bypass to make the current preflight pass.

One fresh thread and one `turn/start` per planned arm. Verify one matching
RPC response/turn ID, correctly ordered/correlated turn start and all native
tool/item events; fail closed on missing/foreign/duplicate/conflicting IDs,
duplicate JSON keys, nonfinite, unexpected RPC/notification, ambiguous send,
early event lacking reply, invalid status, journal failure, missing terminal
or trailing bytes. Allow multiple legitimate tool items and correlated token
usage updates within bounds, unlike the toy; validate nonnegative integer
last/total breakdown, consistency with final observed cumulative totals and
no unexplained regressions. Do not require last=total for a coding turn with
multiple provider invocations. Cached input is subset; reasoning output
reported separately without double-counting in output. No inferred zero for
missing receipt, no projected CLI zero, no private output disclosure. Define
version-specific total/unit semantics and item completion variants from schema
and inspect exact candidate frames before accepting, not liberal parsing.
Deduplicate only where explicitly supported and consistent; refuse ambiguous
duplicates. Command failures from legitimate task work remain data, not
automatic retry. Known permitted native items need exact field/state/ID
validation; forbidden integrations/requests, fallback, malformed or unbound
items stop. Do not claim one tool item per invocation or independent output
streams unless supported by evidence; process metrics unavailable stay null.

Require final successful receipt only after direct clean zero exit, output EOF
(no trailing bytes), verified whole-tree and relay absence, absolute deadline,
capture/receipt integrity and matched fresh post-observations. Intermediate
terminal or telemetry_validated cannot be final success. Retain separately
the task/telemetry/containment outcomes and hard grader outcomes. Task failure,
incomplete code or timeout remains a recorded treatment outcome; unsafe boundary,
schema or infrastructure failure stops qualification and is explicitly classified.
Smoke instrument qualification never measures treatment effectiveness. Private
journal stores only bounded metadata/phases; raw events/products stay restricted,
public results use allowlisted counts, digests, booleans and categories.
No local receipt proves provider admission or resolves consumed attempts.

### 4. S4/S5/S6 acceptance details and remaining owner evidence

- S4: use existing calibrated R-001 controls (8/8 combined R-001/R-005
  control outcomes in the neutrality correction), frozen rubric, product-only
  archive and independent classification. Reviewers receive identical neutral
  material in independently randomized order, opaque ID mapping held separately;
  independently retain six raw 1–5 ratings, uncertainty/missingness, separate
  arm guesses and S5 suppression flag where applicable. Keep product docs even
  if revealing; report blinding risk. Owner confirms two available independent
  humans and prior-output absence; training/calibration is distinct from
  mechanical receipt. No cross-study reuse assumed (section 17 exact identity
  comparison required prospectively). Current public #9 and #21/branch history
  support earlier no-output statements, not proof of private absence.
- S5: keep zero_credit_observation_v1 observation policy. Owner-approved
  included allowance/capacity thresholds in each actual complete provider
  window's **observed units**, no toy 15% reuse or percentage-to-token
  conversion. Proposed matched freshness at most 30s at reserve/startup/
  pre-turn and after worker teardown for each arm and end of block; require all
  observations bound to same account/manifest/runtime/window identities and
  unchanged reset epochs, reset strictly beyond planned block deadline
  (candidate 60 minutes), no positive/unknown credits, reload explicit off,
  ordinary included ChatGPT-only route, no API/paid fallback or purchase.
  If headroom insufficient/unknown, observation expires, billing drifts,
  reset crosses, account changes, or owner withdraws, stop before another
  arm. No live account or billing observation obtained. These observations
  are not a spend cap and concurrent allowance usage is unresolved.
- S6: prepare exact **non-runnable** manifest only after verified inputs;
  preserve frozen B,C,A,D order for this historical R-001 proposed smoke
  unless separately reviewed new manifest specifies permitted prospectively
  frozen order. No additional attempts; max four serial 600s agent caps
  plus 60s evaluator each within reviewed block window; no smoke/pilot now.
  Separately seek owner approval of actual manifest, alias/recovery residual
  risks, fresh headroom/capacity and first-arm stop/continuation policy.
  S7 remains gated on qualified smoke, >=8 separate pilot tasks, prospective
  power/analysis and separate approvals. No protocol, D, margin or outcome
  change.

### 5. Offline evidence from this review

Current base `ccd3dea5ff4c688401092b6250122d10a4ff127e`, open unassigned #21, no newer owner.
Remote comparison from e8414082 shows only two Markdown additions.
Local Git tree `45f0e9dcbb06d38e4c452c3524de92189f809c8c` matches E1.
Raw Git bytes for prereg (SHA-256 fcd04d3671bedb18b33605cd5e1a7be5800a4be83c6a5f6ad75f1197fbc32755)
and frozen proposal (e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba)
were verified by hashing `git show HEAD:<path>` bytes. Current public
self-ablation branch remains at 3c14bd949e84116b1792d8ad08a15701fe0da1c6;
Ponytail branch remains 6b108eb92c12b4556c5d061483b149546b1ed409.
Issue #9 remains open; [fixture milestone](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/9#issuecomment-5414603086)
reports no treatment run. This does not attest private absence or authorize reuse.

Six new synthetic probes against unchanged E1 study runner and preflight:
CPython 3.14.3 Windows, exit 0, six true counterexamples (not six passes).
Reproduce at the exact source, `research/harness`, `python -B -` with stdin:

```python
import json, copy
import runner as h, preflight as p
from test_preflight import example
def parse(*rows):
    return h.parse_events(('\n'.join(json.dumps(x) for x in rows)+'\n').encode())
u={'input_tokens':10,'cached_input_tokens':3,'output_tokens':4,'reasoning_output_tokens':2,'cache_write_input_tokens':0}
t={'type':'turn.completed','usage':u}
assert parse(t)['qualified']
print('terminal_without_thread_or_turn_accepted=true')
assert parse(t,{'type':'item.completed','item':{'id':'x','type':'command_execution','status':'completed','exit_code':0}})['qualified']
print('post_terminal_tool_accepted=true')
bad=copy.deepcopy(t); bad['usage']['reasoning_output_tokens']=-1
assert parse(bad)['qualified'] and parse(bad)['reasoning_tokens'] is None
print('negative_native_reasoning_field_accepted_and_not_normalized=true')
assert h.parse_events(b'{"type":"error","type":"turn.completed","usage":{"input_tokens":10,"cached_input_tokens":3,"output_tokens":4}}\n')['qualified']
print('duplicate_json_key_accepted=true')
zero={'type':'turn.completed','usage':dict.fromkeys(u,0)}
assert parse(zero)['qualified']
print('zero_only_completion_without_observation_accepted=true')
record=example()
for window in record['facts']['quota']['windows'].values():
    window['reset_at']=record['now']+1
assert p.qualify(record)['synthetic_policy_pass'] and not p.qualify(record)['runnable']
print('reset_inside_proposed_study_block_synthetic_pass=true')
```

The synthetic parser accepts a terminal without thread/start, a post-terminal
tool, negative native reasoning field without normalization, duplicate JSON
key, projected zero-only completion with no native observation. The historical
preflight only checks reset in future, not beyond study block. Its positive
verdict remains explicitly quarantined/non-runnable. Do not broaden these
synthetic helpers into an authoritative adapter. Combined with §6 of the
retired contract, these define targeted fake-only delta cases for the actual
future app-server/controller pre/post and watchdog paths; receipt field
semantics, authority and safe finite caps need independent review before
implementation. No changes to executable code or existing tests; E1 not rerun.

**Next offline implementation decision:** independently review the above
minimal architecture and staged gate split, then qualify only the affected
study adapter/controller delta using existing fakes (positive multiple tool/
usage, both response orders, exact treatment staging; all negative cases
above; failure/no replay/teardown and handoff). Reach an actual pinned no-turn
boundary only under separate authorization; no sign-in/model/provider
activity here. If the same reviewed containment cannot support this study
without expanding trusted authority, HOLD rather than adapt safety controls.
S2, S3, S4, S5 remain blocked; S6/S7 pending. No further speculative marker
engineering.
