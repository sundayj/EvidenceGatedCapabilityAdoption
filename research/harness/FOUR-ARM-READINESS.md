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
