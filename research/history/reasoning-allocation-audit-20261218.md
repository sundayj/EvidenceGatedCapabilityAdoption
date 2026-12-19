# Historical audit: candidate prompts and reasoning allocation

18 December 2026 · Exploratory discovery only · **HOLD live execution**

## Decision and evidence boundary

The historical practice was real, but two mechanisms must not be conflated: preparing an experiment-specific execution prompt and choosing a model/reasoning configuration before execution. The first survives as an explicit bounded work specification, including the reusable Goal prompt. The second exists as a historical operator practice, a host-specific cost-aware delegation policy, and a conditional telemetry requirement in the public methodology. It is not a mandatory candidate-level allocation gate in the inspected public skill. There is no demonstrated universal autonomous adherence.

This is an audit, not an adoption decision, causal comparison, new methodology version, or amendment to the frozen Phase I protocol. Historical cases and derivatives are discovery material only. No live experiment, smoke, pilot, provisioning, or agent launch was performed.

## Provenance and chronology

Public main was inspected at [4e10baf2](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9). The returned main history contained 67 commits; dated snapshots below establish the earliest *located* evidence, not the first occurrence anywhere. Private sources were read in place and are deliberately not linked or reproduced here.

| Date (2026) | Evidence | Interpretation |
| --- | --- | --- |
| Aug 22 | Retrieved historical conversation records describe a persistent tracker/Goal workflow with a model and reasoning recommendation accompanying each Codex prompt, escalating with difficulty. | Earliest located operator/planning practice; retrospective conversation retrieval is not a primary runtime receipt. It predates the public repository. |
| Aug 23 | Initial [skill](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/c3371fd321f2d031105eb6f494b1c899828bd4d9/SKILL.md), [tracker](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/885de506b75378d5cb5141169699c6452bb25e16/templates/tracker-schema.md), [candidate template](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/35acbc8cbf8436804a76bdfe248bfe07f968e094/templates/candidate-template.md), [Goal prompt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/3f602fc154124b2963a6660b464f48d9a1976563/templates/goal-prompt-template.md), [schema](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/9b8c18fcfcdc794b5080c8d1d385c43508ced0e8/schemas/experiment.schema.json). | Bounded experiment handoff and explicit evidence criteria were formalized, but none of these inspected initial artifacts made model/effort recommendations a required candidate field. |
| Aug 23–25 | Four historical manual workbooks inspected by metadata and bounded tab reads (candidate, experiment, overview and relevant handoff tabs). Two contain a dedicated Codex Prompt tab. One holds at least three explicit experiment-specific copy/paste packets, plus a broader Goal; another holds a program-level prompt and next-experiment handoff. | High confidence that prompts were preserved in practice. No dedicated model/effort recommendation field or explicit setting located in these sampled rows; not proof that conversations never recommended them. Other two workbooks have no dedicated prompt tab. |
| Aug 29 | A host repository's autonomous execution policy explicitly routes bounded/mechanical work to lighter configurations, localized work to mid-tier configurations, and ambiguous/invariant-heavy work to stronger configurations, where runtime controls permit. Policy commit inspected in place; public [sanitized case](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/a31e8ffb57c389510df904e1a66a7f8cc65349bc/examples/payspan-delegated-agent-routing-case-study.md) provides the publication-safe reference. | Earliest located versioned autonomous routing policy. Explicit selection *intent* is proven; per-agent applied configuration and compliance rate are not. |
| Aug 29 | [Telemetry guidance](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/fdc7d77c486a13fea731d84a6603812b6082a411), [tracker](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/5736d10666eefcc71937491fadedde063ca59bb0), [schema](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/ad57391cd2a09ac93b6d32fa5588e88c018c0a3f), [skill](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/4366192a8c459f60dce6ea142adcfaacba3198f6), merged [PR #20](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/pull/20). | Reasoning/model already used or known is recorded conditionally, including delegation rationale and use. This is measurement, not a selection or enforcement gate. |
| Sep 1–Nov 19 | [Pre-autonomy snapshot](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/2a62f090365dc7eb1767ad7f63d3ae60566b995e/SKILL.md); [autonomous governance change](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/68560d2e07b01da95985b763d745a7e306ae09c6), merged PR #25. | Actor-neutral, versioned authority changed the decision/approval mechanism, while conditional telemetry survived. Inspected versions do not introduce or remove a required pre-execution effort selector. Do not attribute the gap to the November change. |

## Current specification

At the pinned main SHA, the root and installed copies of the skill, Goal template, tracker schema and experiment JSON schema were checked for exact text equality.

- [Skill](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9/SKILL.md): candidate investigation, bounded hypotheses, scope/evidence, mandates and durable state are required where applicable. Record execution configuration when available and materially useful; preserve delegation provenance when known.
- [Candidate template](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9/templates/candidate-template.md): no suggested prompt/model/effort field.
- [Goal template](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9/templates/goal-prompt-template.md): reusable handoff, restatement of each admitted experiment's hypothesis, bounded scope and evidence criteria. No candidate-specific literal prompt storage or model/effort recommendation required.
- [Tracker](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9/templates/tracker-schema.md) and [experiment template](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9/templates/experiment-template.md): model/reasoning is execution provenance, not an admission requirement.
- [JSON schema](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9/schemas/experiment.schema.json): execution_telemetry is not top-level required; primary_model and reasoning_level are nullable and optional inside it. No dedicated requested/resolved/applied effort comparison or prompt digest required.
- [Execution ledger](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9/templates/execution-ledger-template.md) and [guidance](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/4e10baf229dbb2648d358c3a4bd320b89cdcc1b9/references/execution-telemetry.md): support economic analysis, provenance, non-overlapping delegation and unknown values. Do not infer serving configuration from recommendation or agent declaration.

Thus there is no verified regression of a mandatory *public* routing rule; rather, historical operator behavior and host policy were not fully generalized into an enforceable public selection requirement. Prompt semantics survived more clearly than literal prompt handoff.

## Autonomous implementation evidence

A private database-backed engineering implementation was inspected at an exact repository revision, including its candidate/experiment records, work-order type, execution-session provenance, command contracts, ticket instruction assembly, persisted schema and projection/receipt paths. Findings below are sanitized.

- Canonical candidates carry identity, capability, purpose, value, state and priority. Experiments carry hypotheses, scope, evidence criteria, boundary and decision linkage.
- Assigned work orders contain structured task instructions, evidence, tool/side-effect limits, stop conditions, output contract and source-revision binding. They can act as an execution packet without requiring a manually authored prompt for each candidate.
- The inspected canonical candidate, experiment and work-order types do not require a model/effort recommendation. The work-order executor recommendation is an outcome recommendation, not a model-selection directive. Executor-session identity provides provider/thread provenance, not proof of effective model/reasoning.
- Separate runtime configuration surfaces can express reasoning effort, and some routing policies are task-sensitive. That establishes available controls, not that the EGCA work-order candidate determines them. A user-selectable effort, explicitly requested effort, provider receipt and observed actual configuration are different evidence levels.
- The earlier read-only history audit inspected database-backed program, decision, work order and bounded event history snapshots. It proved record linkage can be sampled, but did not establish per-work-order delivered prompt, requested/resolved/applied model/effort, or complete temporal history. This audit did not query the live database anew. Existing work-order state or a later outcome alone cannot prove runtime adherence.

**Verdict:** explicit autonomous routing policy existed; operational capability exists in parts of the host; candidate-level fidelity is **unknown** until exact run-bound telemetry is linked. Do not label missing data noncompliance, and do not credit policy text as an execution result.

## Historical cases for the two studies

The published selective-routing case already supplies one bounded retrospective observation: repository activity window 19m36s, prior estimate 2–5 hours, user-observed roughly 4% product usage, recorded validation, and later durable-state repair. The underlying policy and subsequent correction commits were separately inspected. Timing is a commit window, not end-to-end agent runtime; the product percentage is not tokens or money; prior preparation, task mix and absent applied-effort receipts confound attribution. Keep the repair in the total-delivery accounting.

**Study 1 (utility):** reconstruct a cohort of eligible assigned tasks; distinguish assisted, autonomous and mixed work. Join task/candidate and experiment to the contemporaneous prompt or bounded packet, actual configuration and acceptance/rework/exposure records. Report missingness first. Compare cost per independently accepted task, downstream repair, interventions and delivery, not merely speed. Historical routing cases cannot establish EGCA causality or supply an ordinary-practice control just because routing evidence is absent.

**Study 2 (efficiency):** reconstruct each decision checkpoint and whether an additional, higher-cost reasoning pass could have changed the action or satisfied a required threshold. Separate required independent verification, newly uncovered failure path, changed evidence boundary, duplicate investigation and workflow fault. Include escalation that found a defect and early stopping that would have missed it, as well as redundant escalation. Review checkpoints blinded to later outcomes first. Never use low reported usage as proof of quality or characterize every Repeat as waste.

Minimal candidate record for retrospective extraction (not a schema change):

- program/candidate/experiment/work-order revision, dispatch and run/turn/attempt identity; deduplicate projections/imports;
- canonical input digest or linked bounded packet/version and evidence that the executor received it;
- recommended configuration and rationale (if any), requested configuration, resolved model/effort, runtime evidence of applied configuration (if exposed), fallback/inheritance/override and evidence quality;
- pre-transition uncertainty, decision criteria, escalation or continuation reason, required independence;
- elapsed/human time, runtime tokens/cost/usage in original unit, retries, cancellation, rework, outcome and source provenance.

Keep recommendation-only, request-attested, provider-resolved and applied/observable as separate levels. Mark not exposed, not recorded and unavailable separately. Critically, compare settings at exact run/turn level, not current defaults or actor identity. Private historical mapping stays in its authorized environment; no raw prompts, private repository identifiers/URLs, financial/business data, or runtime logs enter public research.

## Next decision and coordination

1. Use a small, read-only, outcome-independent matched sample: consecutive historical work orders with available session links, including immediate stops, repeats, abandoned runs and escalation. Reconcile exact revisions and runtime receipts where authorized. Report linkage and configuration coverage before any association estimate.
2. Check whether historic session logs retain parent/child model, effective effort and fork/inheritance provenance, and whether settings are configurable in that runtime. No new session needed. Where provider application is not exposed, leave it unknown.
3. Do not add routing machinery until this evidence distinguishes absence of a rule, inability to configure, ignored recommendation, and mere unobservability. If the gap is practically material, a *separate prospective* study may compare fixed-effort versus evidence-triggered allocation while keeping risk/verification gates and acceptance identical. It is not Phase I or the already proposed single stopping-instruction comparison.
4. Coordinate on [issue #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21), referencing the [two-study plan](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/33c0d1ea5569775f6017de3314570963e0bccd36/research/README.md). Phase I holds model and reasoning effort constant across A–D, C vs D primary, A vs D prespecified contrast. Do not add model/routing arms, change pinned D, alter fixtures, thresholds, allocation, gates or launch guards.

**Disposition: retain as exploratory evidence; no methodology change; HOLD live execution.**
