# When does added process earn its cost?

Research plan addendum • 2026-12-18 • [#21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21) • reviewed at E34 (`d26b1833`)

**Decision: ADAPT the follow-up research plan. HOLD execution.** Keep the [preregistration](../egca-self-ablation-preregistration.md), [pins](FOUR-ARM-READINESS.md) and [readiness gates](READINESS-TRACKER.md) unchanged. This extends the [validity audit](farooq-validity-audit.md) and [earlier review](four-paper-review.md). The proposed cross-model comparison needs its own design review and preregistration. No new Phase I endpoint, arm, task, telemetry requirement, spend or approval is implied.

The evidence supports a narrower question than whether capable models need harnesses. For a specified task class, which parts of the process improve outcomes, which change the cost of reaching them, and which protect an external boundary? A model-facing instruction, an execution tool and an independent acceptance check have different functions. Reducing the first two does not authorize weakening the third.

## Evidence from four full-text preprints

Version-specific review of the methods, results, appendices and limitations. The studies use different outcomes and workloads. Their numbers cannot be pooled into an EGCA effect size. No independent replication or systematic novelty claim.

### Pan et al. — [HarnessTax](https://arxiv.org/abs/2612.05657v1), December 2026

**Design.** Table 1 and Appendices A–B separate 7,092 main runs from the broader 11,887-run release. Claude Code, Codex and Pi ran eight models on 30 SWE-bench Lite and 30 Terminal-Bench 2.0 tasks with three attempts each, plus 63 TB4 CPU tasks once. Science used six models on 70 tasks once. Cursor has partial coverage. Different effort settings and task lengths limit comparisons between benchmarks.

**Finding.** Across 72 matched contrasts on the first three benchmarks, 37 cost differences and zero success differences survived Holm correction (§4). The median cost ratio was 1.33 among 36 pairs meeting the authors' ±10 percentage-point similarity criterion. At ±5 points only 9 pairs qualified and 61 remained inconclusive (Appendix B.1.8). Almost all nine were near a floor or ceiling. Lack of a detected difference cannot establish practical equivalence.

**Mechanism and limits.** Repeated prompt prefixes, unused tool descriptions and growing histories can cost more than the apparent number of steps suggests (§6, Appendix C). The 3× TB2 example changed delegation instructions for Sol at high effort, with observed success 63.3% to 60.0%. It does not estimate a universal cost of installing a subagent tool. At max effort both comparison variants also used modified limits (Appendix D.1). Inspect outcome sensitivity to external benchmark retrieval, refusal handling and transport limits (§7, Appendix E). API translation, caching and list-price accounting complicate transfer to actual billing (Appendix G). Public tasks and limited interactive coverage leave production safety unanswered.

**EGCA implication.** Preserve the distinction between cost differences, equivalence and an inconclusive comparison. A cheaper unsuccessful run does not establish efficiency. Record the pricing basis separately from consumption.

### Fan et al. — [An Empirical Study of Harness Design for Coding Agents](https://arxiv.org/abs/2609.20804v1), September 2026

**Design.** A common loop across 176 settings, three Nemotron-3 sizes and Mistral Medium 3.5, 500 SWE-Bench Verified tasks and 89 Terminal-Bench 2.1 tasks. The planning intervention bundled an instruction, reminder, persistent plan and update tool (§2.1, Appendices A–B). Tool changes also affected prompts, file tracking and diagnostics.

**Finding.** With tight windows, avoiding overflow explained much of the context-management benefit. Rule-based elision followed by selective summarization was economical. Recoverability saw little use. Planning reduced median SWE turns from 108 to 74 for Nemotron 550B and 68 to 53 for Mistral, largely in post-edit verification (§4, Fig. 8). The smallest model sometimes benefited by continuing longer. Interface preference could reverse by benchmark.

**Limits.** One run per setting per task. Planning and interface variants used T4 at 128k only. Appendix C validates behavior labels against humans, but fewer verification actions alone cannot establish that every omitted check was dispensable. Model size confounds training and tool proficiency. Treat shortened verification as a mechanism hypothesis to check against independent correctness and safety outcomes.

**EGCA implication.** Evaluate both early abandonment and excessive checking. Additional instructions may reduce total cost when they improve stopping decisions. Preserve all required verification.

### Hu et al. — [Beyond the Model](https://arxiv.org/abs/2609.32459v1), September 2026

**Design.** Ten Qwen and DeepSeek variants, mini-SWE-agent and OpenCode. Matched samples were 300 SWE-bench Pro repairs, 70 ProgramBench generation tasks and all 54 GitTaskBench tasks. Component tests used 200 ProgramBench tasks with two models (§§4–5). ProgramBench used a reduced step cap. Model ranking is an imperfect proxy for capability.

**Finding.** The advantage of a richer interface tended to narrow for capable repair models, with a nonmonotone family pattern. More open-ended workloads could reverse this relationship. For Qwen3.7-Max and DeepSeek-V4-Pro respectively, specialized delegation added 5.91 and 4.46 ProgramBench score points. Compression lost 4.86 and 3.85 points. Generic delegation hurt both. The combined package added 7.37 and 6.21 points (§5.2, Figs. 11–12). Tool use, planning and prompt volume can move in different directions (Table 7).

**Limits and transfer.** Repository generation differs from brownfield changes. The study cannot attribute combined gains by summing component estimates. Compression can prevent overflow yet discard requirements. Delegation with a narrow job differs from an open invitation to delegate. Neither result determines whether a separate validator shares the executor's failure modes. Preserve our blocked strata and distinguish independent validation from general assistance.

### Li et al. — [SkillsBench](https://arxiv.org/abs/2602.12670v4), June 2026 revision

**Design.** Across 87 tasks, eight domains and 18 configurations, three selected trials per condition yield 9,396 result slots. Native skill loading, paired task environments and deterministic checks support comparisons. Appendix B.10 explicitly favors skill-dependent tasks and rejects easy unaided ones. Appendix N prioritizes healthy scored trials, with timeout backfill and replacement of incomplete coverage. This targets a different population and failure policy from EGCA.

**Finding.** Mean success rose from 33.9% to 50.5%. Software engineering gained 11.6 points on 16 tasks. Thirteen of 87 tasks had negative deltas (Tables 2–3, §5.1.3). Heavy procedures and displacement of better strategies can hurt. Tables 8–9 group different tasks by skill count and documentation size. Only five tasks were in the longest bucket. Those associations do not set an optimal module count or word limit.

**Limits and transfer.** Appendix D.6's self-generation audit selected extreme cases and found discovery and authoring overhead. Offering, loading and applying a skill are distinct. Appendix L prices only ten configurations and some token counts are approximate. Gains may include additional examples, resources or context (§6.1). Keep assigned-arm comparisons even when D declines activation. Selecting only tasks that appear to need EGCA would bias the question.

## Existing study — implementation guidance within the frozen contract

| Existing step | Apply during already planned work | Boundary |
| --- | --- | --- |
| S4 task and review checks | Apply §7 eligibility and the six strata without requiring an expected EGCA win. Keep legitimate alternative solutions and grader counterexamples. Preserve blinded product review. | No new exclusions or fixture edits. Do not select on observed treatment performance. |
| S6 manifest review | Reconcile existing common model, effort, runtime, repository instructions, tools, limits and permissions. Distinguish package availability from observed invocation where receipts permit. | No automatic replay, package substitution or new logging inside treatment context. An applicability decision is legitimate under §6. |
| S7 simulation and reporting | Retain the earlier joint precision check. Simulate plausible discordant paired successes, floor/ceiling effects and task heterogeneity alongside §8 power. Preserve §18 intention-to-treat and failure rules. | Keep C versus D primary. A 90% interval inside ±0.25 architecture points and a 95% lower success bound above −5 percentage points answer different questions. Apply the critical veto and S5 suppression rule. |
| §14 cost interpretation | Preserve geometric-mean reduction of at least 20% in tokens or elapsed time with at most 10% increase in the other. Use existing secondary counters to interpret tool and check activity. | Keep cached usage, list-price estimates and external setup expense distinct. Unknown usage stays unknown. No invented conversion from subscription allowance. |

The existing protocol controls if any guidance conflicts. Preserve §23 deviation handling. Do not add post hoc confirmatory analyses. Existing Phase I evaluates the pinned package at `2071895` within one common harness. It cannot establish effects of 0.4.0 governance, model scaling or persistence across sessions.

## Separate prospective track — does the C versus D effect change by model?

1. **Offline feasibility first.** Inventory common support for model revisions, tool schemas, effort, context budgets, cache accounting, rate limits and version stability. If the same interface cannot run both models, label the comparison as model–harness pairs. Decline a model-only interpretation. No credentials, host changes or trial calls needed for this planning step.
2. **Smallest informative contrast.** Start design work with two independently characterized, pinned model revisions in one family and C/D only. Use an independent capability criterion fixed before seeing EGCA results. Without one report revision differences only. Two revisions cannot establish a general capability trend. Replicate across a second family before broad claims. A/B remain in the original experiment. Include them in a separate future design only to answer baseline or minimum-process questions.
3. **Prevent leakage and drift.** Use a separate held-out task set drawn under the same eligibility rules with all six strata represented. Match tasks across both models and arms. Block and randomize within task and time window, use fresh isolated contexts, balance ordering and preserve identical external checks. Freeze every setting, missingness rule, budget and stop criterion before data. No automatic reuse of pilot, smoke or Phase I observations.
4. **Falsifiable target.** Estimate (D minus C on revision 2) minus (D minus C on revision 1) for blinded architecture score. A declining advantage predicts a negative interaction. Estimate it directly with task-clustered intervals. Different significance labels across models do not establish an interaction. Report paired hard outcomes, vetoes, cost ratios and stratum uncertainty separately. Prespecify a meaningful interaction margin, sample simulation, multiplicity, missingness and cost ceiling before approval. Allow reversal, stable effect or inconclusive evidence.
5. **Decision.** If evidence is imprecise or confounded, retain current scope. A replicated difference motivates a version-specific activation study. It cannot alone remove safeguards or identify a causal component. Preserve §20's bridge/removal sequence and §19's separate longitudinal study. Any later retirement proposal must name the prior failure, tested applicability range, independent regression check and rollback condition.

## Novelty audit — can a mandatory step become optional?

**2026-12-18 decision: narrow the claim.** Prior work already covers retirement based on measured utility, self-pruning, component valuation, and restoring earlier skill libraries. Do not claim priority for any of these or for combining evaluation with lifecycle management. The candidate contribution is an empirical test of whether a rule for relaxing a *mandatory engineering procedure* improves decisions across externally versioned coding agents, including the cost and errors of requalification itself.

This was a targeted title, abstract and methods search across agent skills, harness optimization, software process tailoring, intervention optimization and de-implementation, including backward references from SHarP. It is neither exhaustive nor an independent replication. The agent papers below are preprints. Check later versions and forward citations before any priority claim.

| Prior work | What it already contributes | How to build on it |
| --- | --- | --- |
| [TrackRL](https://arxiv.org/abs/2610.25126), skill tracking and lifecycle sections | Randomized skill exposure within training groups, accumulated utility and unaided mastery, incubation, retirement, harmful removal and possible regeneration after forgetting. Closest precedent. | Use paired trials on fixed released models. Distinguish continued competence without a mandate from evidence of harm. Avoid inferring internal mastery from black-box success. |
| [SHarP](https://arxiv.org/abs/2610.04178), §3 | Single-module ablations rank removable harness elements by performance and token effects. Pruned combinations face held-out tests. | Use as a screening comparator. Recheck the whole reduced package and charge screening cost. |
| [SkillSV](https://arxiv.org/abs/2608.04562) | Dependency-aware valuation of rules, examples and scripts inside a skill, with deletion and length-matched controls. | Preserve dependencies. Use a length-matched sensitivity check only if content and token effects need separation. Padding can itself influence behavior. |
| [Ratchet](https://arxiv.org/abs/2605.22148), §3 and A4 | Outcome-based retirement, ablations of its own management mechanisms and restoration of a prior snapshot after repeated regressions. | Benchmark against simpler retirement rules. Store the exact reversible revision. Do not borrow thresholds. |
| [When Agent Skills Go Stale](https://arxiv.org/abs/2611.22525) | Environmental changes can make previously useful instructions costly or harmful. Selective repair can preserve valid material. | Keep repair, narrower applicability and retirement distinct. Changing tools and model simultaneously confounds attribution. |
| [Dynamic Agent Skills](https://arxiv.org/abs/2607.10113) and [Harnesses That Improve Themselves](https://arxiv.org/abs/2611.22299) | Surveys already connect admission, lifecycle management and validation of runtime updates. | Use as citation maps. Review rollback and maintenance systems before asserting a gap. |
| [Software Process Tailoring](https://www.jmis-web.org/articles/766) and [Collins et al. on factorial designs](https://pubmed.ncbi.nlm.nih.gov/25092122/) | Context-dependent engineering processes and efficient evaluation of interactions predate coding agents. | Use a small factorial follow-up when two coupled procedures may substitute for each other. Preserve the registered order in §20. |
| [De-implementation trials review](https://pubmed.ncbi.nlm.nih.gov/36183140/) | A separate literature studies how to withdraw practices deemed low-value. | Measure both whether the obligation actually disappeared and what happened to downstream outcomes. This is a design analogy. |

### Falsifiable extension after the registered studies

**Example.** A team requires a formal written hypothesis for an architectural change. Could a concise decision question replace it for one task class after a model upgrade? Keep investigation, acceptance criteria, permissions, hidden grading and independent validation constant. This maps to the second component in §20 and does not promote it ahead of the first. Making an artifact optional differs from forbidding agents to produce it voluntarily.

1. Establish whether the original obligation ever earned its place. Without prior evidence of benefit, describe a test of present necessity. To claim obsolescence, also demonstrate a meaningful decline in incremental benefit across comparable settings. A shift from significant to nonsignificant alone is insufficient.
2. Compare required and optional instructions within each pinned revision, matched on unseen task, environment and resource policy. Estimate the change in the requirement effect across revisions. Keep assignment primary. Describe actual voluntary use separately. A small implementation contrast limits conclusions about eliminating the underlying behavior.
3. Before outcomes, freeze task families, independent reference checks for the original failure, margins, critical vetoes, sample size, review schedule and handling of repeated looks. Separate screening, selection and untouched confirmation tasks by repository family where feasible. Include ordinary work, rare failure probes and cases where additional architecture is justified. Report stress probes separately from prevalence estimates.
4. Use a common evidence budget to compare always-required, always-optional, a one-time ablation decision and periodic evidence-based reassessment. Fit decisions on earlier evidence only. Score them on fresh later blocks. A single revision pair can test changed need. It cannot establish repeated-policy superiority. Avoid selecting the best policy on its evaluation set.
5. Test the policy itself. Report false relaxations against independently confirmed failures, unnecessary retention when sufficiency is demonstrated, unresolved cases, restoration delay, task outcomes and cost including review, monitoring and requalification. Preserve separate denominators for unresolved decisions. For each cost unit, break-even volume is reassessment cost divided by positive per-task savings. No positive savings gives no finite cost break-even. Do not offset a critical failure with savings.
6. Retain when evidence is inconclusive. Scope any supported relaxation to the exact rule, task family, model, harness and grading revision. Outside that scope the existing requirement applies. Restore the known version on a prespecified critical recurrence, audit attribution separately, and require the governing predecessor to admit changes. Never use this exercise to waive external authority, safety controls or independent acceptance checks.

**Falsifier.** If a static policy yields comparable protected outcomes at lower total cost, or reassessment misses the failures the requirement prevented, the adaptive policy has not earned default adoption. Publish the negative result. Reuse the existing decision record for applicability, evidence, restoration and review triggers. No new coordinator or runtime automation is justified at design time.

## Coordination with infrastructure

This research-only change adds one file beside the earlier review. [Issue #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21) and the readiness tracker remain the infrastructure handoff. E34 is the reviewed snapshot. Subsequent host evidence stays with that workstream. No gate is closed here. The infrastructure work can continue without rebasing on this addendum. Before integration, compare the draft with the current cumulative branch, retain newer evidence and recheck frozen file identity. No cloud setup, model launch, reviewer recruitment or changes to the installed skill follow from this plan.
