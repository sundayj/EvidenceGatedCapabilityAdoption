# EGCA research plan

18 December 2026 · [Coordination issue #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21) · [Readiness tracker](harness/READINESS-TRACKER.md)

**HOLD all live execution.** This is the program-level priority order for research. It changes no registered hypothesis, comparator, treatment, task, analysis, margin, sample rule, gate or authorization. The [frozen protocol](egca-self-ablation-preregistration.md) governs Phase I. The field evaluation and stopping experiment below are proposals requiring separate prospective specifications before execution.

Our aim is to help engineers and automated systems deliver useful software that remains correct in use, can be maintained and justifies its cost. Two decisions determine the research agenda.

| Study | Decision | Evidence a team should receive |
| --- | --- | --- |
| 1 · Value | When is EGCA worth using? | Quality, downstream defects, successful delivery and total effort by task and operating mode |
| 2 · Efficiency | When should an investigation end? | A tested stopping rule, risks of stopping early and evidence of time saved or lost |

## Where the existing work fits

Phase I tests immediate decisions on isolated tasks. Keep ordinary behavior (A), a concise gate (B), Lite (C) and pinned full EGCA (D). **C versus D remains primary.** The prespecified A versus D contrast informs Study 1. Keep the other contrasts, multiplicity controls and cost rules as registered. The arm comparisons inform Study 2 but cannot isolate the effect of one stopping instruction. Do not treat the pinned D as a test of later versions.

Keep longitudinal claims separate under §19 and preserve the component sequence in §20. Historical cases are discovery material only. Exclude them and close derivatives from independent confirmation. Never use observed treatment outcomes to change Phase I. Report uncertainty, harm and inconclusive results alongside any gains.

## Study 1 · Useful software at a defensible cost

Compare EGCA with the ordinary workflow under the same repository rules, model, permissions, review, safety and release requirements. Separate assisted development from autonomous execution. Record interventions, rescues, abandoned work and changes of operating mode. Keep original assignment for analysis.

**Field proposal.** Enroll consecutive eligible tasks before outcomes are known. Specify intended user behavior, acceptance checks, risk, delivery window and minimum exposure up front. Randomize within project, risk and mode where feasible. Assign related work together to limit carryover. Freeze the actual methodology revision, worthwhile benefit, harm limits, budget, sample size and analysis before collecting prospective outcomes.

- Proposed primary measure is the share of all assigned tasks delivered on time, independently accepted for intended use and free of confirmed attributable defects during 30 days of observed use. Report delivery, acceptance, exposure and defects separately. Count non-delivery as a delivery failure. Separate insufficient exposure and incomplete follow-up from clean outcomes, with prespecified bounds for missing observations.
- Check regressions, reopens, reversals and severity independently. Distinguish defects found before merge, after merge but before release, and during use. A merged repair alone cannot establish production impact. Use a fresh maintainer and a follow-up change to test whether prior reasoning and documentation help.
- Report elapsed delivery time, human review and repair minutes, agent usage and monetary costs separately. Include failures and rework in group totals. Report effort per accepted change with adequate defect follow-up, plus incremental cost per additional success when estimable. Show sensitivity to the value of avoided rework.

Recommend use only for contexts where gains justify the burden under prespecified quality and safety limits. Replicate outside the originating team before broad recommendations. A critical attributable regression warrants investigation even if averages improve.

## Study 2 · Does another experiment change the decision?

**Candidate instruction to test, not an adopted change**

> Before optional investigation continues, identify the pending decision, the unresolved uncertainty and plausible observations that would lead to different actions. If no feasible observation would change the action or cross a required evidence threshold, close that inquiry or defer the unresolved commitment.

Apply this to both acceptance and rejection. Carry evidence forward only within the tested boundary. Reopen for a changed artifact or environment, a new requirement, conflicting observations, or unreliable measurement. Preserve mandatory checks, independent verification, planned replication, required confidence thresholds and safety gates. Never convert a missing prerequisite into approval.

**Retrospective screen.** Sample consecutive decisions including immediate stops, rejections and unfinished cases. Reconstruct the record as it existed at each checkpoint. Reviewers first see only evidence available then. Record the earliest defensible action and any live uncertainty. Reveal later evidence separately and classify the next step.

| Classification | What distinguishes it |
| --- | --- |
| Required verification | The obligation stands even if the result is unsurprising |
| New evidence or changed scope | A plausible outcome could change the decision or meet an evidence threshold |
| Possible duplication | Same claim, unchanged conditions, sufficient prior evidence and no identifiable decision consequence |
| Workflow or tooling fault | A stale state, failed check or missing link forces more work |
| Unknown | Timing, evidence, authority or provenance is missing |

A repeated command, unchanged verdict or unused hypothesis alone proves no waste. Count avoided errors and justified reversals as well as candidate excess effort. Distinguish elapsed gaps from active work. Include cases where stopping early would have been harmful.

**Prospective test.** Compare the same pinned EGCA version with and without the one instruction on fresh matched tasks. Include misleading early passes, bad tests, settled decisions and real changes of scope. Keep independent grading and required safeguards identical. Measure total time through verified completion, tokens, rework, missed defects, premature rejection and unsafe acceptance. Predeclare margins, savings, precision and vetoes. Recommend simplification only if worthwhile savings survive downstream rework and quality bounds rule out unacceptable loss.

## Historical evidence and custody

1. Build the denominator from source work records, including failed, deferred and unmerged work. Search for EGCA evidence separately. Distinguish documented use, explicit ordinary practice, mixed and unknown. Silence in a PR does not identify a control.
2. Reconcile database-backed program events, work orders, document versions, ticket links, ledgers, spreadsheets, PRs, reviews and release history. Use program-scoped IDs, revision and event order. Map historical imports to originals. Collapse mirrored records and related PRs into decision and delivery units. Keep unresolved collisions out of counts.
3. Record source, time, observed action, evidence boundary, follow-up, exposure and confidence. Retain negative results. Report coverage and missingness before comparisons. Historical associations cannot establish causation.
4. Keep raw records, source links, organizational identifiers and mappings in their authorized private environment. Publish only reviewed, non-identifying summaries. No live source mutation or transfer into benchmark fixtures.

## Coordination and stop conditions

| Workstream | Next useful work | Boundary |
| --- | --- | --- |
| Engineering history | Reconcile source coverage and candidate cases for both studies | No causal or defect-free claims from missing reports |
| [Evaluation feasibility](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/3f8bf3d973d32ae3b432046f233a1499741b9e95/research/harness/feasibility/README.md) | Validate graders against plausible wrong solutions, estimate review capacity and attainable precision | Simulations do not measure EGCA effects |
| [Readiness](harness/READINESS-TRACKER.md) | Qualify only the remaining conditions for safe comparable runs | Keep all restrictions and frozen inputs intact |
| [Literature and methods](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/2a6fd2e5410300f5e5cda04abb4ea1097a5b940e/research/harness/model-harness-research-plan.md) | Retain relevant validity checks and prior analysis | Defer novelty, cross-model expansion, automated policy retirement and additional platforms |

This ordering supersedes competing follow-up priorities in earlier proposals. Preserve their evidence. Use issue #21 for handoffs and the existing tracker for execution readiness. Before adding work, name which decision it could change or which necessary condition it could satisfy. Park work that serves neither study.
