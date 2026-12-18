# EGCA minimum-process study and Farooq et al.

2026-12-18 · [Study #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21) · **ADAPT planning. HOLD execution.**

Static source and evidence review at harness `91f910d` (E31), main `4e10baf`, preregistration `3c14bd9`, Ponytail fixture source `6b108eb`. [Tracker](READINESS-TRACKER.md) remains authoritative. This review adds prospective checks to existing work. It changes no treatment, test, scoring rule, runtime guard or authorization. Existing calibration and host results below come from repository records. No new agent or infrastructure runs.

## What could be claimed

[Farooq et al., Information Fusion 136, 104444 (2026)](https://doi.org/10.1016/j.inffus.2026.104444), especially pp. 7–9, 19–24 and 27, is closely related work. Its survey and proposed protocol already connect evidence validity to release decisions. Section 7 explicitly includes revocation, escalation and continuous reassessment. Appendix C pairs tests with thresholds, remediation and retained evidence. Claims of inventing evidence gates, traceability or conditional autonomy would overreach. The paper supplies no comparative estimate of how much EGCA process pays for itself.

The candidate contribution is a blocked comparison of the incremental cost and architectural benefit of four specific instruction packages across prespecified brownfield task strata. The primary question concerns Lite versus the pinned full package. An informative result could favor simplification or remain inconclusive. Originality across the wider literature remains open.

- **History.** `bf5a21f` added cumulative branch isolation. `c89367e` withdrew provisional Ponytail integration. `4366192` added execution telemetry before the D freeze. At `2071895`, the packaged skill blob starts with `eb142ded` and the root copy with `1f4e32f3`. Verify the packaged path in [§5.4](../egca-self-ablation-preregistration.md) and [the pin table](FOUR-ARM-READINESS.md) during staging. The proposal's substitution is unapproved.
- **Current method.** [0.4.0 history](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf/CHANGELOG.md) and [methodology](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf/references/methodology.md) add revision-bound mandates, evidence independence by failure domain, actor-neutral admission and evaluation of a successor by its predecessor (`68560d2`). Farooq §7 calls for human approval at elevated risk. EGCA distinguishes the actor from the authority and evidence required for a transition. External authority boundaries still apply.
- **Limit.** Phase I estimates package effects, including applicability decisions. It cannot isolate instruction length from process content, establish the value of later governance, or answer longitudinal questions (§19). Keep the [cross-model review comparator](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/f0ddbb1/research/competing-baselines-validation.md) separate. A later study could present matched valid and stale revisions plus correlated and independent validation records, then count erroneous admissions and unnecessary blocks against prespecified decisions.

## Evidence and remaining uncertainty

| Paper | Repository evidence | Decision |
| --- | --- | --- |
| §4, Fig. 8 and Algorithm 1, validity audit | [Provenance](source-provenance.json), [amendments](fixture-amendments.json) and §9 address source identity and run isolation. Public fixture files include hidden tests and solutions. A clean guest cannot rule out training exposure. | Keep R-001 instrumentation-only and R-005 calibration-only. Record exposure separately for future tasks. |
| §§4, 8, gaming | [Calibration](calibrate.py) compares baseline, two references and an anti-reference per fixture. [Correction](evidence/neutrality-correction.md) removed two leading passages and records eight expected control outcomes. R-001 tests CLI/environment precedence and attribution. R-005 checks unauthorized changes and resulting state. | These show discrimination for known cases. They cannot exclude hardcoding or untested failure paths. Validate each new grader against a plausible wrong solution. |
| §§4, 9, review | [Packet builder](reviewer_packet.py) limits roles, checks hashes and normalizes archive metadata. Its own result leaves human blinding unproven. §§12 and 21 separate product quality from ceremony. | Keep two trained blinded reviewers, separate ratings and guesses under S4. Check residual cues in product files. Private prior-output absence remains unresolved. |
| §9, efficiency and replication | §§8, 11–16, 18 already provide a separate pilot, blocked analysis, uncertainty, hard-outcome veto and separate token/time costs. | Preserve these. Report setup overhead separately where observable. Never infer dollar savings from tokens alone. |

## Appendix C applied to infrastructure

Use the [existing E15–E31 evidence](evidence/study-adapter-offline-20261216.md). These are scoped correspondences, with no assertion of compliance.

| Control | Existing boundary and next evidence |
| --- | --- |
| Tool isolation and least privilege | E15 retains the disconnected guest, host headroom, aggregate resource limits and private storage. E29's 8 GiB installed cannot supply 8 GiB available before guest allocation. E30's deferred experiment changes no limit. |
| Runtime containment and change control | E24 calls for one pinned guest, duplicate-start refusal, external crash cleanup and independent resource evidence. Keep teardown and denial receipts alongside positive checks. Prior synthetic lifecycle results leave actual host containment open. |
| Provenance and authorization | E31 is a proposed N2 host with an isolated nested guest. Project, quota, cost, pins and provisioning approval remain open at this snapshot. Retain S3 grader separation, S5 capacity and S6 manifest review. Signed provenance and operational compliance cannot be inferred from checksums. |

Use the checklist structure selectively. For example, zero failures in 500 independent representative trials gives a one-sided 95% exact binomial upper bound of 1 − 0.05^(1/500) ≈ 0.597%, above the nominal 0.1% target in Table C.1. Correlated calls further limit interpretation. Keep §11's rare-event caveat. Algorithm 1 line 19 also leaves the validity multiplier and human weight without a calibration procedure sufficient for this study. Retain raw outcomes and report exposure limitations separately.

## Research plan update

Use the existing manifest and analysis artifacts. No additional arm, mandatory agent calls or changes to primary endpoints.

1. **S4/S7 task selection.** For each candidate record source revision, public task/solution/test availability, dates relative to the model cutoff where known, runtime isolation and any direct memorization evidence. Mark unknowns explicitly. Keep evaluation material outside the agent workspace. Document eligibility decisions before exposure under §§7–9 and 17. If a fixture leaks the answer, quarantine it before use and log the reason. Preserve excluded records.
2. **S4/S6 instrument checks.** Verify common instruction bytes, tool access and actual D package identity. For new tasks exercise a known failure, legitimate alternatives and a plausible shortcut against the grader. Example from R-005 is a denial response that still mutates state. Keep review guesses separate from quality ratings. If masking or validity fails, apply §23 before proceeding. No retroactive rescoring.
3. **S7 power and interpretation.** §8 explicitly powers detection and equivalence for the architectural composite. §11.1 also requires a 95% lower bound above −5 percentage points for success. During the planned simulation, estimate the chance of clearing that bound and the joint decision under plausible paired failure rates, task heterogeneity and within-task dependence. Include sensitivity to sparse failures. Report uncertainty if pilot estimates are unstable. Preserve the 80% architecture targets, ±0.25 margin, veto, multiplicity and prospective sample rule. Insufficient precision can leave simplification unresolved even when architecture is equivalent.
4. **Reporting.** Label results with the exact D revision, evaluated strata and model window. Retain failures and deviations. Report task-level variation and separate setup costs where available. Route any actual protocol change through §23. Smoke remains excluded from effectiveness inference.

## Additional literature by decision

This targeted review covers primary-paper abstracts. A systematic novelty search remains open. Findings motivate checks and supply no EGCA effect estimates.

- [Gloaguen et al., Evaluating AGENTS.md (2026)](https://arxiv.org/abs/2602.11988v3) found higher average inference cost without general success gains from repository context files. Preserve common context and count treatment overhead. Their intervention differs from EGCA.
- [Kapoor et al., AI Agents That Matter (2024)](https://arxiv.org/abs/2407.01502) motivates comparing cost and quality together and retaining simple baselines. Keep A and B even if D performs well.
- [Aleithan et al., SWE-Bench+ (2024)](https://arxiv.org/abs/2410.06992) identifies weak tests and potential leakage in coding evaluation. Separate exposure risk from grader adequacy during task selection.
- [Yao et al., τ-bench (2024)](https://arxiv.org/abs/2406.12045) evaluates end state and consistency across repetitions. Inspect side effects and task-level variability. Its all-trials-success metric would answer a separate question from the frozen primary contrast.
