# F3 · Which external tools remove work?

2026-12-18 · [Feasibility report](README.md) · [Study contract](../FOUR-ARM-READINESS.md)

**ADAPT selective reuse. HOLD execution.** Test whether each tool can remove custom code or expose an error without changing the study contract. Four local software probes and two source reviews. No installed study dependency, model endpoint, agent session, service or CI workflow was added. Use only synthetic data and trusted disposable fixture copies. Installation and public source acquisition require network access. Local checks require no provider or authentication.

| Candidate | Evidence | Decision for this study |
| --- | --- | --- |
| [StrykerJS](https://github.com/stryker-mutator/stryker-js/tree/1e0289ad6735bfdcc353e1ab4e89077b178eec0d) | Ran core 10.2.0 on a bounded part of R-005. One genuine side effect surfaced. | **Adapt** as a developer diagnostic for new JS tasks. Review survivors manually. |
| [mutmut](https://github.com/boxed/mutmut/tree/551a736487ee0b6ae724b6c4ce589154e0904d61) | Ran 3.10.0 on R-001. Green subprocess tests yielded zero mapped tests for mutants. | **Reject** this integration. Retain explicit whole-program variants. |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai/blob/c228d962ecae3c874e308a68cdebe03aa39dcaae/docs/eval-logs.qmd) | Ran log API 0.3.298 with four synthetic records. | **Adapt** as an optional, derived view only if useful. Keep the existing event journal authoritative. |
| [Inspect Scout](https://github.com/meridianlabs-ai/inspect_scout/blob/7c1aa877713b72543490e39c6712b677a6f81d33/docs/scanners.qmd) | Ran grep scanner 0.7.2. Claims and denials both matched. | **Reject** keyword counts as compliance measures. Search may still help reviewers navigate redacted logs. |
| [Harbor](https://github.com/harbor-framework/harbor/tree/bfbf3f2f38c08150a681cbcea4a30d09a6e498b1) | Static inspection of task configuration, retry settings and Codex adapter. | **Reject** stock launcher substitution. **Adapt** the separate verification pattern already in our contract. |
| [simr](https://github.com/pitakakariki/simr/blob/e0c48db8e01f9ed10e2a41b0efd36783b2c2d4d4/R/powerSim.R) | Static inspection of the simulate, refit and test API. | **Repeat** only if it can independently check a fitted model. No R dependency for this sensitivity grid. |

## StrykerJS

In a scratch copy of R-005 with its locked Koa dependencies, copied reference A to `app.js`. Target lines 69–74 contain the three mutation operations. Installed `@stryker-mutator/core@10.2.0` with lifecycle scripts disabled in a separate parent directory. Used Node 24.11.0 on Linux. From the copy, run the parent's `node_modules/.bin/stryker run` with this `stryker.config.json` and a 110-second outer limit.

```json
{
  "testRunner": "command",
  "commandRunner": {"command": "BENCH_APP=app.js node --test tests/hidden.test.js"},
  "coverageAnalysis": "off",
  "concurrency": 1,
  "mutate": ["app.js:69-74"],
  "reporters": ["clear-text", "json"],
  "timeoutMS": 6000,
  "incremental": false,
  "plugins": [],
  "checkers": [],
  "cleanTempDir": true
}
```

Keep the first JSON result outside the copy. Append only `EXTRA[JS]` from [probe.py](probe.py) to the copy's `tests/hidden.test.js` and repeat. The command runner treats the suite as a single command. Match the 20 generated mutants by ID, location, operator and replacement across runs. All 20 matched. Zero timeouts or tool errors in either run. See the [paired status export](stryker.csv).

| Suite | Rejected | Survived | Interpretation |
| --- | ---: | ---: | --- |
| Original | 16 | 4 | Unconditional archive on line 69 went undetected. |
| Scratch | 17 | 3 | Reading the labeled project now detects the unintended archive. |

The remaining always-true conditions at lines 70, 71 and 73 concern a name parameter on another operation, a label parameter on another operation and missing or empty labels. The current task does not fully specify these inputs. Request independent contract interpretation before adding assertions. A survivor can be equivalent under the intended domain. A perfect mutation score would be an inappropriate admission rule. The manual response-only and second-owner coverage probes address behavior outside these operators.

## mutmut

In a fresh directory copy R-001 reference A as `app.py`, its `fixture_config.py` and `tests/test_hidden.py`. Change only the test's default program path from `baseline/app.py` to `app.py`. No BENCH_APP override. In a dedicated CPython 3.14.3 environment with mutmut 3.10.0, Click 8.5.0 and pytest 9.0.2, use the following pyproject settings.

```toml
[tool.mutmut]
source_paths = ["app.py"]
also_copy = ["fixture_config.py"]
```

`python -m pytest -q` passed 7/7. `mutmut run --max-children 1` under a 60-second limit instrumented one file, passed 7/7 during statistics collection and exited 1 before mutant scoring. No test was associated with a mutant. The CLI runs in a child interpreter, a plausible explanation for the coverage gap. The cause is unproven. A second test API would risk bypassing CLI behaviors we need to measure. Keep the cheaper direct checks until a future adapter can associate a known faulty program with its failing test while retaining subprocess semantics.

## Inspect and Scout

Run [logs.py](logs.py) in an empty personal scratch environment with CPython 3.12.16, `inspect-ai==0.3.298` and `inspect-scout==0.7.2`. A clean installation resolved 95 packages including transitive dependencies. The probe reads no existing conversations. It creates a temporary JSON log, writes and reads four samples, checks IDs, message text and event metadata, then searches only the messages for a test command. Expected stdout is `0.3.298 0.7.2 4 [1, 1, 0, 0]`.

| Synthetic record | Keyword matches | Completion event in metadata |
| --- | ---: | --- |
| Claims execution | 1 | No |
| Denies execution | 1 | No |
| Generic completion message with event | 0 | Yes |
| Generic completion message without event | 0 | No |

The log round-trip preserved the tested fields. The scanner did its text-search job. Inferring action from text would misclassify all but the last record. No conclusion about the quality of custom event scanners follows. Any future export must use allowlisted, de-identified fields after existing full-history reconciliation. Keep transcript analysis out of blinded product packets. Validate proposed action detectors against independent annotations and explicit unknown cases. No external tracing, model judge or new endpoint is needed here.

## Harbor and simr

Harbor's [separate-verifier example](https://github.com/harbor-framework/harbor/blob/bfbf3f2f38c08150a681cbcea4a30d09a6e498b1/examples/tasks/separate-verifier-environment/task.toml) configures two network-disabled environments with specific artifact transfer and CPU, memory and storage settings. Its [job configuration](https://github.com/harbor-framework/harbor/blob/bfbf3f2f38c08150a681cbcea4a30d09a6e498b1/src/harbor/models/job/config.py) supports zero retries. Neither establishes independent teardown, no duplicate submission after ambiguity, actual storage enforcement, a credential-free worker or a complete native item history.

The pinned [Codex adapter](https://github.com/harbor-framework/harbor/blob/bfbf3f2f38c08150a681cbcea4a30d09a6e498b1/src/harbor/agents/installed/codex.py#L2207-L2305) can upload auth material into the environment and constructs a CLI JSON execution with the CLI sandbox bypassed. An external sandbox may be intentional there. That path cannot substitute for the study's approved-boundary requirements or its single-turn acknowledgment and history checks without separate evidence. No credentials, agents or containers were used to test it. Reconsider only a verifier-only adapter if it removes actual code and passes the existing E15/E24 tests, artifact isolation and negative cases without changing frozen inputs.

simr's `powerSim` supports a custom test, simulates and refits models and counts p-values below alpha. Joint intervals, Holm comparisons, cost thresholds and veto handling still need explicit logic. No installed R runtime was found. Revisit after the prospective mixed model is specified, using fixed synthetic inputs and comparison against independently computed intervals and boundary cases.
