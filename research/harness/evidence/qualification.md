# Engineering qualification — 2026-12-13 UTC

Decision: **Adapt / remain blocked at the smoke-readiness gate.** The small
stdlib implementation supports local synthetic instrumentation and control
calibration. It does not qualify a real experimental execution host. No model
execution, experimental session, pilot, purchase, provider change, methodology
change, publication or merge was performed. The real launch path is absent and
unconditionally refuses, including when supplied forged readiness booleans.

## Provenance and scope

Started clean on `research/self-ablation-harness` at
`c588a47af8057e2c30ed97089f8e5f2f40f93d84`. Read root repository instructions,
the readiness contract and the complete governing preregistration at
`3c14bd949e84116b1792d8ad08a15701fe0da1c6`. Inspected canonical issue #21 and
all three comments existing at inspection, plus the pinned R-001/R-005 fixtures,
controls, tests and envelopes from
`6b108eb92c12b4556c5d061483b149546b1ed409`. The source is in this repository's
Ponytail research history; a first lookup in a separate Ponytail repository
returned 404 and was corrected. No inference about prior treatment absence was
made from issue history.

The original D commit `20718957c333dcde9ddf0dbdb0dd36d7c73c9072` and verified
skill blob `eb142dedb09e7aece5eac6ced05ff54d5b43b08e` remain governing. The
manifest hashes the entire original skill package. The newer D revision is
identified only as a pending substitution. The six dimensions, margins, veto,
sample-size and analysis requirements remain unchanged.

The minimal implementation consists of one stdlib runner, synthetic producer,
unit tests, trusted-control calibration adapter, deterministic proposal generator,
and local JSON evidence. No orchestrator, database, dashboard or general agent
launcher was added. Existing public fixtures were reused, not redesigned.

## Executed evidence

Final command:

```text
python -m unittest discover -s research/harness -p test_runner.py -v
Ran 11 tests in 18.924s
OK
```

The interpreter was the local locked CPython 3.14.3 virtual environment.
Tests cover success; nonzero exit; malformed/unknown JSONL; missing usage;
invalid usage; duplicate tool IDs; timeout and normal-exit descendant cleanup;
deterministic independent baseline; absence of remotes/source history; untracked
and ignored files; alternate branch refs/commits and bundle verification;
contamination canaries; credential-variable exclusion; reviewer metadata
exclusion; unknown-product-file refusal; unsafe review paths; real junction
rejection; forged-manifest real-launch refusal; and all six modes through a
standalone command-line process. Reusing an output directory fails without
overwriting its attempt record.

Synthetic success stdout (exit 0):

```json
{"failure_class": null, "kind": "synthetic_instrumentation_only", "telemetry": {"errors": [], "qualified": true, "reasoning_tokens": null, "tool_failures": 0, "unique_tool_count": 1, "usage": {"cached_input_tokens": 3, "input_tokens": 10, "output_tokens": 2}}}
```

Synthetic negative, malformed, missing, timeout and orphan modes return 2,
respectively classified `process_nonzero`, `telemetry_invalid`,
`telemetry_invalid`, `timeout`, `telemetry_invalid`. The negative fake child exits
7; the other failures are not turned into zero-valued telemetry or retried.

Independent command entry-point checks are preserved in `cli-refusal.json`:
`check` returns 2 with all blocking reasons; `run` returns 2 with exact error
`real_launch_disabled: verified isolation and subscription-only no-paid-fallback adapter absent`.

Calibration command completed twice; the final adapter additionally verified
original control bytes and installed Koa version. `calibration.json` contains
individual test results and actual installed Python distribution versions.

| Fixture/control | Passed | Failed | Exit | Expected result |
| --- | ---: | ---: | ---: | --- |
| R-001 baseline | 5 | 2 | 1 | Missing project defaults and DEFAULT_MAP attribution |
| R-001 reference A | 7 | 0 | 0 | All pass |
| R-001 reference B | 7 | 0 | 0 | All pass |
| R-001 anti-reference | 6 | 1 | 1 | Only DEFAULT_MAP attribution fails |
| R-005 baseline | 3 | 3 | 1 | Labels absent and unauthorized rename succeeds |
| R-005 reference A | 6 | 0 | 0 | All pass |
| R-005 reference B | 6 | 0 | 0 | All pass |
| R-005 anti-reference | 5 | 1 | 1 | Only cross-owner rename security check fails |

Calibration used an environment allowlist; TOOL_PROFILE, BENCH_CONFIG_MODE,
PYTHONPATH and credential variables were not inherited. The R-001 tests set the
fixture import path themselves and exercised empty settings and precedence.
Known public controls, not generated code, ran on this host. R-005's HTTP listener
was loopback-only for the trusted control tests. This is not network-denial proof.

## Runtime and non-inference checks

Observed: Python 3.14.3, Click 8.5.0, pytest 9.0.2, Node 24.11.0, Koa 3.2.1,
npm 11.13.0, Git 2.51.2.vfs.0.0. Python dependencies are exactly hash-locked;
Node dependencies are package-lock pinned and installed with scripts disabled.
No global installation or setting was changed by the harness setup.

Installed CLI returned `codex-cli 0.154.0`. `codex exec --help` exposes `--json`,
`--sandbox workspace-write`, `--ephemeral`, `--ignore-user-config`,
`--ignore-rules`, `--strict-config`, model/config options and stdin prompts.
`codex login status` returned **Logged in using ChatGPT**. No credential values
were read. These commands made no model request. CLI warnings reported inability
to create temporary PATH aliases in the command sandbox. No successful isolation,
model availability, skill discovery or billing qualification follows from help
text or login type. Parent coordinator is separately auditing host provenance.

## Negative findings and limitations

- Initial default shell startup produced unrelated profile errors. Later commands
  ran without a profile. The `python` PATH alias was inaccessible; installed
  CPython 3.9.13 did not satisfy the fixture. The already-installed CPython 3.14.3
  was used to make a local environment; no substitute Click version was accepted.
- Two initial junction tests failed during fixture creation with OS **Access is
  denied** in the command sandbox. After checking user authorization, the final
  authorized synthetic test runs outside that sandbox passed all tests, including
  the real junction check. This was not an automatic approval-review rejection.
  No unresolved junction operation remains.
- Windows jobs enforce process cleanup, not filesystem/network/auth isolation.
  Termination is immediate on this platform; graceful tree shutdown is not
  claimed. The POSIX path is untested. No malicious untrusted-code evaluator has
  been implemented or qualified.
- Fixture export excludes hidden controls and upstream history, but this host
  can still access the research tree. Hidden tests are public upstream, so
  future host separation cannot prove absence of training exposure.
- Redaction tests prove synthetic canary and metadata handling only. Independent
  product/process classification, residual arm inference and two blinded human
  reviewers remain pending. Product documentation is never silently deleted.
- Full event-schema compatibility, exact available model, skill discovery,
  dedicated subscription auth, quota, no-paid-fallback enforcement, offline
  execution image and verifiable host/network isolation remain unqualified.
  Fresh homes, worktrees and fake processes were rejected as isolation evidence.
- R-001 prompt filename changed mechanically. Old SHA-256:
  `43fbfb5a3e4d10023ce511a2b8c75297eb4bb8e83aa79a47ba2b94a791839afd`;
  new: `c7871b18e36f9d4df54b367d49b1a1322076b5eba733120bd25a88e0b7afdbc1`.
  Baseline's explicit defect comment and fixture-config test-oriented comment
  remain unchanged pending independent neutrality review. No treatment meaning
  or control behavior was changed.
- R-001 is excluded from confirmatory use. R-005 remains calibration-only;
  positive controls do not establish independent classification or headroom.

## Proposed freeze and next gate

`freeze.py --check` returned **manifest reproducible**. Proposed manifest SHA-256:
`48355c8ab8535a94593042d7b0b598647c183d6c78a068cbf4567af79a80ee40`.
Reproducible exported baseline commit:
`6f6d4bd8b2f8af9a6635d0c8ce8bfdaee564fb19`.

Unknown inputs are explicit nulls with blocking reasons. The proposal is not a
frozen executable run authorization. The 4-run cap, 600-second agent limit,
60-second evaluator limit and no automatic retry policy are proposed smoke
settings. Real agent time, cost and reasoning tokens are not measured here.
Existing planning range remains 88k–360k input-plus-output tokens across four
runs (cached input is a subset), not a quota guarantee or hard token cap.

Next: independent coordinator review of code/evidence and genuinely isolated,
subscription-only host qualification; resolve original-D substitution and prior
output/cross-study questions; complete neutrality/blinding review; freeze a new
executable manifest only after those gates and separate smoke authorization.
No effectiveness claim is supported by these engineering checks.
