# Can the minimum-process study resolve its primary question?

2026-12-18 · [Issue #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21) · [Preregistration](../../egca-self-ablation-preregistration.md) · [Readiness tracker](../READINESS-TRACKER.md) · [Tool decisions and reproduction](tools.md)

**ADAPT planning. HOLD all live execution.** The 480-run minimum alone is a poor basis for budgeting. In the middle sensitivity scenario, equally good Lite and full arms clear both the architecture equivalence interval and correctness bound in only 9.67% of simulated experiments. Human review could cost hundreds of hours. Establish review capacity and test quality alongside infrastructure qualification.

## Scope and coordination

This is an experiment branch from [E34](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/d26b1833eb47a3a3315bff2ada6713d4e125259e) for eventual integration into `research/self-ablation-harness`. It extends the [joint precision proposal](../farooq-validity-audit.md) and [R-005 diagnostic](../four-paper-review.md). The [literature and policy branch](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/55b8a7a3ba031b1f1d77d5ea3d7ea6cf23211ddd/research/harness/model-harness-research-plan.md) owns cross-model and retirement hypotheses. No change here to those plans, the shared tracker, the four arms, original D, thresholds, fixtures, prior receipts, launcher or authorization. No new evidence number in the infrastructure sequence.

- **Readiness thread** — continue E34's outstanding checks. Keep independent agent and grader boundaries. Harbor's stock Codex launch conflicts with this study. No provider admission, VM, service change, paid use, live turn, smoke, pilot or recruitment occurred. S2–S5 remain blocked, S6/S7 on hold.
- **Review thread** — retain the original Phase I claims and analysis. These data cannot establish model capability trends, the value of longitudinal state or a retirement policy. Future treatment adherence should use validated observable actions, with separate data for delivery, behavior and product quality. No compliance-based exclusions or scoring.
- **Before integration** — compare the cumulative head and this directory against E34. Preserve newer tracker and literature changes. The protocol SHA-256 is `fcd04d3671bedb18b33605cd5e1a7be5800a4be83c6a5f6ad75f1197fbc32755` and historical smoke proposal SHA-256 is `e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba`.

## F1 · Statistical feasibility — ADAPT

**Question.** Can the minimum design satisfy both §8 architecture power targets, and how often would equal arms also clear §11.1? At equal total run count, does sampling more tasks help? All inputs below are hypothetical. No measured EGCA effects or pilot observations enter this calculation.

[simulate.py](simulate.py) runs 10,000 synthetic experiments per design and scenario, 36 cells in total. It reuses random draws across counterfactuals within each cell. [Full results](sensitivity.csv) use proportions. At most 0.50 percentage points of Monte Carlo standard error per estimate, approximately ±0.98 points at 95% in the worst case. Assumption uncertainty is much larger.

### What changes the decision?

Middle scenario. Detection assumes full EGCA improves architecture by exactly 0.25. The other columns assume zero average difference in architecture and correctness. The last column additionally assumes 25% true token savings and unchanged time.

| Tasks × repeats per arm | Four-arm runs | Reviewer hours¹ | Detect +0.25 | Architecture equivalent | Correctness noninferior | Both | Both and cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 24 × 5 | 480 | 160 | 35.77% | 41.39% | 24.22% | 9.67% | 8.06% |
| 24 × 20 | 1,920 | 640 | 81.03% | 93.50% | 59.38% | 55.46% | 50.34% |
| 48 × 10 | 1,920 | 640 | 94.41% | 98.37% | 67.09% | 65.98% | 63.28% |
| 96 × 5 | 1,920 | 640 | 98.19% | 99.60% | 70.20% | 69.90% | 68.79% |
| 72 × 10 | 2,880 | 960 | 99.52% | 99.91% | 83.83% | 83.74% | 82.31% |

¹ Two independent reviewers at an illustrative ten minutes each if all runs yield reviewable solutions. Halve or double these figures at five or twenty minutes. Training, task preparation, infrastructure and inference are additional. Rates in the final column condition on no safety or suppression veto. We cannot estimate those risks here.

- At 480 runs, both intervals clear in **39.12%, 9.67% and 1.44%** across low, middle and high scenarios. Even the low scenario, which clears both architectural power targets, can often leave correctness unresolved.
- At 1,920 runs, moving from 24 × 20 to 96 × 5 raises that fraction from 89.23% to 93.07%, 55.46% to 69.90%, and 11.24% to 43.24%. Broader sampling helps under these task effects. It also needs 72 more eligible, independently reviewed tasks. Equal run count does not imply equal total cost.
- At 72 × 10 in the middle scenario, changing true token savings from 25% to exactly 20% takes the three-criterion rate from 82.31% to 42.78%. Near a point-estimate threshold, roughly half of estimates may land on either side. Similarly, detection of a true 0.25 difference and meeting the observed materiality threshold are distinct. At 24 × 20, detection is 81.03% while the material finding occurs in 49.97%.
- The frozen 80% targets apply separately to detection and architecture equivalence. No new joint threshold is proposed. None of these rows selects or authorizes a sample size.

### Assumptions and checks

| Scenario | SD of task-specific C−D architecture effect | Per-run architecture SD per arm | D success | Shared task difficulty shift | C-specific success shift |
| --- | ---: | ---: | ---: | ---: | ---: |
| Low | 0.125 | 0.50 | 95% | ±2 pp | ±2 pp |
| Middle | 0.25 | 0.75 | 90% | ±4 pp | ±5 pp |
| High | 0.50 | 0.75 | 80% | ±8 pp | ±10 pp |

- Six equally sized strata. A shared random sign per task shifts all composite means by ±0.25 around 3 and changes success probabilities in the same direction. C has independent zero-mean task shifts for quality and correctness. Per-run independent symmetric deviations produce bounded possible composite scores. A, B and D share the same expected score unless D receives the +0.25 shift. Bernoulli successes are independent conditional on task probabilities.
- The planning approximation averages repeats within each arm and task, then uses paired task differences with within-stratum variance, equal stratum weights and t critical values with tasks minus six degrees of freedom. Zero estimated error is inconclusive. The full §16 mixed analysis, family effects, reviewer disagreement, missing outputs, heterogeneous strata, cost-quality dependence, floor/ceiling behavior and rare veto events still need explicit pilot-informed modeling. This script cannot qualify the final analysis.
- `detect` uses two-sided Holm correction across C–D, B–C, A–B and A–D at .05. `material` additionally requires an observed D gain ≥0.25. `equiv` requires the entire 90% interval within ±0.25. `ni` requires the lower endpoint of the two-sided 95% success interval above −0.05. `both` is their intersection on the same draws.
- `both_save25/20/10` add §14.1. Geometric C/D token ratios center at .75, .80 or .90, time at 1. Mean paired log ratios have variance (0.20² + 0.50²/repeats)/tasks, correlation .5 and independent noise from quality. The rule accepts either ratio ≤.80 if the other is ≤1.10.
- Across the grid, C–D Holm rejections under the full null range from 1.15% to 1.54%. At the respective margins, equivalence calls range from 2.35% to 5.72% and correctness passes from 2.35% to 3.17%. These deviations warrant calibration of finite-sample intervals, especially with sparse failures. The simulator checks contrast SE, Holm stop/order, strict boundaries, cost limits and seeded determinism. Two complete runs produced identical CSV bytes.

**Next decision.** Before choosing a pilot allocation, bound review hours and task sourcing. Eight tasks × four arms × two repeats would take 64 runs. A 48-run design cannot repeat all 32 cells twice. If that budget is considered, predeclare which cells repeat and test variance identifiability before any run. The pilot stays separate from smoke and confirmation. Use eligible tasks across all six strata, respect §7 family, language and risk quotas, and preserve §18 failure handling. Record where architecture is unscorable and model missingness prospectively. Refit the exact analysis on synthetic data and repeat the §8 power calculations with pilot uncertainty before freezing confirmation. If resources cannot support the design, report that limitation without loosening margins.

## F2 · Grader discrimination — ADAPT

**Question.** Can each original grader reject plausible wrong implementations while allowing both legitimate references? [probe.py](probe.py) applies each change independently to a disposable copy of reference A. [Results by control and failed assertion](probes.csv) cover 16 programs × two suites. A/B here are fixture references, unrelated to treatment labels.

| Fixture | Defects that passed the original suite | Added behavioral checks |
| --- | --- | --- |
| R-001, Click | Environment overrides explicit CLI, repeated CLI tags truncated, source inferred from a matching value | Combine CLI with environment, supply two tags, explicitly pass the configured jobs value and verify its source |
| R-005, Koa | Response-only label, first-project-only labeling, rename and archive applied to copies, every operation archives the target | Read back allowed state, check unaffected fields and another project, exercise the second owner, verify persisted rename and archive |

Both original and scratch suites accepted all four reference implementations and rejected both baselines and both anti-references. Original suites accepted all eight selected defects. Scratch suites rejected all eight with the intended assertion. The R-005 response-only example repeats an earlier finding. Stryker exposed the always-archive case, which is counted once in the eight. These targeted examples were selected during development. They provide regression evidence and cannot estimate prevalence or out-of-sample grader accuracy.

**Use for future fixtures.** Check positive and negative outcomes, state after a fresh read, unaffected state, legitimate alternatives and a fresh independently authored negative control. Keep ambiguous behavior out of grading until reviewers resolve it against the prompt. R-001 stays instrumentation-only, R-005 calibration-only. A fresh checkout reproduced the complete CSV byte for byte. These scratch assertions are proposals. The frozen tests did not change. Any prospective adoption requires reviewed provenance, a documented decision and fresh affected calibration under the existing protocol.

### Reproduction

Run from this directory on a clean LF checkout of this branch in a disposable development environment. All inputs are public inspected controls. Never point these scripts at submissions. The analysis and tool environments are separate from the locked grader. No study runner import or launch is required.

- Simulation used CPython 3.12.16, NumPy 2.3.5, SciPy 1.17.0. Run `python simulate.py > /tmp/egca-sensitivity.csv` and compare with `cmp sensitivity.csv /tmp/egca-sensitivity.csv`. Seed 20261218, batches of 500. Record different dependency versions separately.
- Probes used Linux, CPython 3.14.3, Click 8.5.0, pytest 9.0.2, Node 24.11.0 and Koa 3.2.1. In a separate virtual environment install the hashed wheels in `../requirements.lock` with `uv pip sync --require-hashes ../requirements.lock`. Use the fixture package lock with `npm ci --ignore-scripts --no-audit --no-fund --prefix ../fixtures/R-005-koa-ownership-policy`. Put that Python and Node first on PATH. Run `python probe.py > /tmp/egca-probes.csv` and `cmp probes.csv /tmp/egca-probes.csv`. Node tests use only ephemeral loopback servers. The script checks fixture source hashes and runtime versions before and after. A failed command invalidates its entire output.
- Local dependency acquisition initially failed certificate validation via npm. The 36 tarballs were fetched over verified TLS, checked against lockfile SHA-512 integrity values and installed with offline npm ci and scripts disabled. The pinned Node binary was checked against its package metadata. This confirms local compatibility only. No cloud or guest attestation follows.

Method references include [On Randomness in Agentic Evals](https://arxiv.org/abs/2602.07150), [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640), [Probe to Generate](https://arxiv.org/abs/2604.01518) and [Coding Agents (Don't) Adhere to Process Requirements](https://arxiv.org/abs/2612.12229). The numerical assumptions above are explicit scenarios chosen for sensitivity analysis.
