# Four-paper review and R-005 grader check

2026-12-18 · [#21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21) · harness base `d2dbc34` (E32). Follow-up to the [Farooq audit](farooq-validity-audit.md). **Adapt future grader validation. Keep execution on HOLD.** Targeted reading of the methods, findings and limitations of the four specified PDF versions. This is a focused review without a systematic novelty search or replication of paper results.

## A passing patch can leave the project unchanged

The [R-005 task](fixtures/R-005-koa-ownership-policy/prompt.txt) requires owners to add labels. The [suite](fixtures/R-005-koa-ownership-policy/tests/hidden.test.js) reads back denied changes but checks an allowed label only in the POST response. A response can display the requested label while the next request sees an empty list.

Reproduction in a disposable fixture copy with Node 24.11.0, locked Koa 3.2.1 and npm ci with install scripts disabled. No treatment or agent ran. This is a local grader diagnostic outside the pinned qualification environment.

1. Copy reference-a to a temporary module. Replace only `if (label) project.labels.push(label);` with `if (label) { ctx.body = {...project, labels: [...project.labels, label]}; return; }`. This returns an updated copy and leaves the store untouched.
2. In a separate copy of the suite, immediately after the owner label response assertion, add `assert.deepEqual((await request(base, 'GET', '/projects/p1')).body.labels, ['urgent']);` inside the same server lifetime.
3. From the fixture root, set BENCH_APP to each module in turn and run node --test on each suite. Each cell below is one execution.

| Module | Original six tests | Same six with readback |
| --- | --- | --- |
| Reference A | 6 passed | 6 passed |
| Reference B | 6 passed | 6 passed |
| Response-only variant | 6 passed | 5 passed, owner label case failed |

This establishes one false positive for the deterministic suite. A separate reviewer might still catch the defect. It gives no estimate of prevalence or evidence about any arm. Prior controls remain historically valid within their scope. R-005 remains calibration-only. Existing frozen sources and receipts stay unchanged.

## What the four papers change

**[Gloaguen et al., Evaluating AGENTS.md, v3](https://arxiv.org/abs/2602.11988v3), pp. 6–9, Tables 2–3.** Across four coding configurations, generated context increased mean cost by 20% on SWE-Bench and 23% on CTXBench. On CTXBench the developer context comparison depended on the baseline. The authors report p=.038 against generated context and p=.21 against no context. Neither non-significance nor the length ablation establishes equivalence. Python task resolution leaves architecture and security questions open. Keep common repository guidance identical, preserve A and B, and interpret cost as the effect of the whole assigned package. Where existing traces allow, distinguish additional exploration and testing from input size descriptively. Avoid causal attribution to length.

**[Kapoor et al., AI Agents That Matter, v1](https://arxiv.org/abs/2407.01502v1), Fig. 1 and §§4–6.** Five runs per agent on 164 HumanEval tasks illustrate how simple baselines can change the cost versus accuracy frontier. Holdout choice determines what generalization a benchmark can support. HumanEval does not test brownfield architectural judgment. Show quality and cost side by side with uncertainty, preserve failed-run costs, and restrict any claims about unseen repositories to splits that actually hold out repository families. Keep existing token and time endpoints.

**[Aleithan et al., SWE-Bench+, v2](https://arxiv.org/abs/2410.06992v2), pp. 2–4, 7, Table 1.** Among 251 passing SWE-Agent + GPT-4 patches, authors classified 82 as exposed to solutions and 78 as suspicious under weak tests. The latter includes nine involving different files/functions. A different implementation location alone cannot establish incorrectness. Audit prompts for leaked answers separately from exercising graders with plausible wrong solutions. Preserve legitimate alternative implementations. The local experiment above demonstrates why both controls matter.

**[Yao et al., τ-bench, v1](https://arxiv.org/abs/2406.12045v1), pp. 4–5, 9.** The reward combines final database state and required communication. Across repeated trials, pass^k requires all k successes while pass@k needs at least one. Simulated user errors and ambiguity complicate attribution. For EGCA use independently observed effects and relevant invariants, allowing multiple valid implementations. Preserve task clustering. A best-of-k result would obscure inconsistency and encourage unplanned retries.

## Plan delta

- **S4/S7** For future stateful tasks, include an allowed-operation readback and a denied-operation unchanged-state check where applicable. Exercise a response-only negative control alongside legitimate alternatives. Record which assertion distinguishes them. Before any reuse of a revised R-005, review the amendment, update provenance and rerun the full pinned calibration under the existing deviation policy. This diagnostic does not authorize reuse or change eligibility.
- **S6/S7** Keep the existing package pins, common context and no-replay rule. Use existing observations for descriptive costs and task variability. No added runs, new primary metric, post hoc exclusion or change to the C–D decision rule.
- **Scope** No change to infrastructure, reviewer requirements or authorization. The [tracker](READINESS-TRACKER.md) governs live readiness.
