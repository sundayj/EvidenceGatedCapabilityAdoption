# EGCA self-ablation readiness tracker

**Decision: HOLD native diagnostic and four-arm execution. GO for offline
evidence review only.** Updated 2026-12-16 against research head
`e3a93d4d2b5020b2584a37642019b1e7c9780722` (pinned native tool-control feasibility).

This is the single gate index for [issue #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21).
It links the evidence and next decisions; it does not replace the
[readiness contract](../self-ablation-harness-readiness.md), frozen
[preregistration](../egca-self-ablation-preregistration.md),
[four-arm readiness](FOUR-ARM-READINESS.md),
[common settings](COMMON-SETTINGS-DECISION.md) or
[native diagnostic contract](NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md).
Later, more specific reviewed evidence supersedes earlier observations only
within its demonstrated scope. No checklist entry authorizes execution.

## Evidence anchors

| Reference | Verified scope |
| --- | --- |
| E1 — [Linux qualification at e8414082](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/e8414082ad2dfaf494fa8037c3415485cfaaafc1), [issue receipt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7785494305) | 17/17 synthetic cases and 16/16 focused regressions, 13/13 LF source hashes, one-submission/refusal and process/relay cleanup in the isolated personal Linux guest. Published tree identical to owner-tested 85110f4cf434b1eb69f2d999dab84f797be58b76. Not native or authenticated-route evidence. |
| E2 — [Lifecycle recorder review](LIFECYCLE-RECORDER.md), [diagnostic contract §1](NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md#1-question-evidence-and-scope) | Historical Windows 19/19 and 55/55 at ea6f6f5ad0e942011834366fb1a14a40394e8343, not rerun at E1. Retains Linux partial failures, teardown reproduction, and exact timeout-only supervisor diagnostic exception; final qualified run does not erase them. |
| E3 — [Prospective native contract at 3e154e65](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/3e154e655989f963e375509915c409ecdb5b91c0/research/harness/NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md), [issue receipt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7789216547) | Reviewed non-executable proposal: exact existing controller seam, 12-file source closure and hashes, success inventory, specific gaps, one-turn/60-second limit and stop contract. Source pin is not installed-runtime attestation. |
| E4 — [Four-arm readiness](FOUR-ARM-READINESS.md), [common settings decision](COMMON-SETTINGS-DECISION.md) | Frozen treatment/task/proposal provenance and prospective common contract, planning ceilings, remaining study readiness. No approved settings freeze, study or capacity receipt. |
| E5 — [Consumed outcome](TOY-INSTRUMENTED-OUTCOME.md), [postmortem](TOY-ATTEMPT-POSTMORTEM.md), [staging negative](evidence/telemetry-staging-20261214.md), [hook review](HOOK-OBSERVATION-REVIEW.md) | Historical attempts remain consumed: first unknown furthest phase, second thread acknowledged and turn flushed but no durable turn acknowledgment. Non-marker command was executable, bundled skills discoverable, and no private hook receipt channel was qualified. Historical controls are not fresh pins. |

## Native diagnostic gates (unrelated constant marker only)

Statuses: **QUALIFIED** = evidence meets this row's stated scope; **BLOCKED** =
a specific missing prerequisite or verification; **UNOBSERVED** = outcome not
yet obtained; **PENDING** = next decision not made. HOLD is the overall
decision, not a gate pass. Dependencies are prerequisites for closing a gate,
not necessarily for drafting or reviewing its offline evidence.

| Gate | Acceptance criterion | Status | Depends on | Evidence | Next action |
| --- | --- | --- | --- | --- | --- |
| N1 — Offline launcher seam | Actual launcher with fake server binds both response/event orders only after matching acknowledgment, refuses missing/malformed/conflicting IDs and journal/trailing output failures; held stdout and stalled children time out and leave no survivors or second send. | QUALIFIED (E1 Linux revision only) | — | E1, E2 | Reuse; no blanket rerun. Requalify affected cases only when a change invalidates evidence. |
| N2 — Distinct future controller contract | Independent review of non-executable binding and exact two positive journal sequences; fail-closed final receipt after clean exit/EOF, teardown and matched pre/post window identity/reset reconciliation. Never redirect or reuse consumed identities. | BLOCKED | N1 | E3 §§2–3, 5; historical controller intentionally rejects new success inventory | [Offline delta review §6](NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md#6-offline-gate-review-and-decision--2026-12-16): version substring and post-reset drift reproduced. Future exact binding/receipt changes identified; defer implementation pending N4 feasibility. |
| N3 — Absolute deadline and bounded resources | One monotonic 60-second whole-process success deadline from before route launch through verified cleanup; finite startup/frame/capture budgets, no reconnect/replay/controller retry; bounded emergency containment after deadline is not success. | BLOCKED | N1 | E3 §4; relative wait and unbounded startup/capture gaps | [Offline delta review §6](NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md#6-offline-gate-review-and-decision--2026-12-16): oversized startup, notification flood and late zero exit accepted in synthetic probes. Candidate bounds identified; defer code change pending N4 feasibility. |
| N4 — Exact runtime and containment | Pin actual source/client/helper/image/dependency/config/route/tool policy bytes and fresh identity; validate strict config, marker-only exact-argv execution gate, empty isolated read-only work, zero enabled skills/integrations, protected journal/credential FDs, denied tool egress/host/grader/history and no escalation; independent owning-reader and denial checks. | BLOCKED | N2, N3 | E3 §§2, 4; source closure known, installed pins unknown; E5 negatives | [Pinned-release feasibility §7](NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md#7-pinned-native-tool-control-feasibility--2026-12-16): no reviewed supported exact gate; Never fallback permits ordinary sandboxed commands, prefix allow can bypass sandbox, shell removal loses telemetry, dynamic tools change path. Reject investigated candidates; stop rather than weaken guard. Owner decision on retiring this diagnostic and separately reviewing study-relevant qualification. |
| N5 — Fresh personal route/settings/headroom | Reviewed binding and current account-matched ChatGPT-only observations; refresh (<=30s) at each required execution gate, ordinary included use, explicit numeric zero spendable credits, reload off, complete windows <=15% used and reset beyond cap; explicit catalog alias/effort/default tier, reviewed alias and built-in recovery risk, no fallback; fresh matched post-observations. | BLOCKED | N2, N3, N4 | E3 §§2, 4; E4 candidate only | Prepare evidence checklist; defer fresh account/catalog reads and acceptance to separately approved window. Recheck at reserve/startup/pre-turn and after teardown; no earlier approval substitutes for freshness. No purchase, configuration change or inference. |
| N6 — One-shot authorization | Independently reviewed exact distinct prospective binding, pins, fake-delta evidence, remaining risks, stop rules, one fresh thread/one turn and 60s cap; explicit separate owner decision. | PENDING (NO-GO now) | N2, N3, N4, N5 | E3 §5 | Present only after prerequisites close; no attempt identity allocation, activation or reservation in this tracker. |
| N7 — Native local telemetry | One submission, matching RPC acknowledgment/turn ID, complete correlated marker/tool/usage/terminal telemetry, clean exit, actual EOF, final receipt, verified whole-tree/relay teardown and bound post-observations; no refusal, ambiguous replay or missing data. | UNOBSERVED | N6 | E3 §3 | Only a separately authorized future one-shot could discriminate local native fidelity. A classified refusal is evidence, not a pass. |

**Not an actionable gate:** provider admission cannot be proven from local
flush, early event, acknowledgment, marker, usage or teardown. Reject any
rerun to prove admission or retrospectively resolve either consumed attempt.
A better-classified local refusal is useful only for the distinct E3 question;
it does not qualify native success or the study.

## Four-arm study gates (independent of the marker)

| Gate | Acceptance criterion | Status | Depends on | Evidence | Next action |
| --- | --- | --- | --- | --- | --- |
| S1 — Governing inputs | Preserve preregistration, historical proposal/checksum, original D and treatment/fixture provenance; original D applies, no unapproved substitution; smoke excluded from confirmation. | QUALIFIED (historical provenance only) | — | E4 immutable pins | Preserve bytes; independently verify actual future staged package and manifest under S3/S6. |
| S2 — Common settings | Explicit same model/effort/speed and supported sampling across A–D; prospective alias/drift/window and bounded native recovery policy accepted, no controller retry or fallback. | BLOCKED | — | E4 candidate policy | Candidate gpt-6-astra/medium/default, no fallback, common 60-minute block and 600s per-arm cap remain prospective; one alias is not immutable weights. Seek a separate study policy decision only with current catalog and drift/recovery evidence. |
| S3 — Study runtime, context and grading | Common authenticated workspace-write/tool-network-isolated runtime and actual native telemetry/context fidelity; fresh per-arm contexts, D-only exact governing skill, no cross-run leakage. Calibrated baseline/references/anti-reference and neutral tasks under pinned dependencies; inventoried final product only into separately isolated grader; generated code treated as untrusted. | BLOCKED | S1, S2 | E4; E1 fake/inert route evidence only | Reconcile existing offline controls and remaining fixture/calibration, deployment and grading gaps; review how to qualify context/usage/tool fidelity on actual runtime. N7, if obtained, would be limited supporting evidence, not sufficient. |
| S4 — Scientific neutrality and review | Two independent blinded trained human reviewers, frozen six dimensions/anchors, separate raw ratings and guesses; prior-output absence, cross-study identity and neutrality confirmed; retain uncertainty and applicable S5 suppression. | BLOCKED | S1 | E4; readiness/preregistration | Reuse [neutrality correction](evidence/neutrality-correction.md) (8/8 control outcomes), existing frozen rubric and R-001 packet builder; independent product classification, reviewer availability/training, arm guesses and prior-output/cross-study identity remain unverified. No recruitment or study runs. |
| S5 — Fresh study capacity | Account-matched observation-based zero credit/reload-off and sufficient declared included headroom for the exact study block, fresh bound pre/post evidence and stop policy; explicit residual billing uncertainty. | BLOCKED | S2, S3 | E4; no fresh study headroom | Prepare separate capacity criteria; no conversion from percentage to tokens or reuse of toy ceiling/approval. |
| S6 — Manifest and smoke decision | Exact independently reviewed new manifest for four serial instrumentation-only runs (max 600s per arm, zero automatic retries), same settings/context, frozen provenance, risk/cost/window/stop rules and separate informed authorization; qualified native fidelity as required by study evidence. | PENDING (HOLD) | S1, S2, S3, S4, S5 | E4 | Resolve upstream gates before proposing a dispatchable manifest; original smoke proposal stays frozen and disabled. No smoke launch. |
| S7 — Pilot/confirmation decision | Qualified smoke fidelity, separately frozen pilot (at least eight tasks), prospective power/analysis and independent approval; preserve C–D primary comparison, margins, veto, clustering and multiplicity. | PENDING (HOLD) | S6 | Preregistration; E4 | No pilot or confirmation authorization; smoke is not an effectiveness result. |

## Invariants and update rule

- Preregistration revision `3c14bd949e84116b1792d8ad08a15701fe0da1c6`;
  governing D `20718957c333dcde9ddf0dbdb0dd36d7c73c9072`;
  frozen proposed-smoke SHA-256
  `e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba`.
  See E4 for fingerprints and byte conventions, not a new freeze.
- Both attempts `dcc48b028ad36df61b069929184fae9c7bdd6fbe` and
  `42f6bd428b45e202b7c58e017340a52c6ccea6ff` remain permanently consumed.
  Preserve historical launch guards. This tracker cannot change execution
  authorization, create reservations, access accounts/providers, or initiate
  native work, smoke or pilot.
- Before editing, check research head and active issue ownership. Update a row
  only against an observable acceptance criterion and a durable evidence link
  (exact tested SHA/digest, relevant commands/results and scope; time and
  freshness window for expiring observations). Keep negative/unknown findings
  and evidence history in the existing notes/issue, never raw private receipts.
- When a material assumption or relevant code/pin changes, mark affected rows
  BLOCKED, cite which evidence was invalidated and qualify only the necessary
  delta. No repeated passing tests for unrelated documentation edits. Do not
  auto-promote dependents or turn partial observations into proof.
- Record Adopt/Adapt/Reject/Repeat decisions only for meaningful unresolved
  capability choices; ordinary work needs no artificial experiment. Reuse the
  existing artifacts; no secondary board, dashboard, automated trigger or
  duplicated receipt ledger. Keep #21 as coordination and decisions, link this
  file rather than duplicating its table.

**Next decision (HOLD):** The bounded tagged-source review corroborates N4
negative actual-client evidence; no supported exact marker-only native shell
control identified. Reject the investigated mechanisms. Preserve E1 and the
five negative N2/N3 probes. Recommend a separate owner decision on retiring
this proposed one-shot diagnostic in favor of a reviewed study-relevant
native-fidelity qualification plan, not weakening isolation or directly
starting smoke. No change to acceptance criteria or execution scope; N4,
N7, S3 and S6 remain blocked/unobserved/pending as applicable. S2/S4 still
require fresh policy and independent human evidence. Do not repeat tests
or modify launch code without a materially new viable path.
