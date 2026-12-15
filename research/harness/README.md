# Engineering-only self-ablation harness

For the family-neutral steps, tested offline preflight commands, expected receipts,
and the bounded Codex/Windows-WSL example, see [qualification walkthrough](QUALIFICATION.md).
The offline checker never authorizes dispatch. The existing proposal/checksum are
historical frozen bytes; do not regenerate them to absorb new offline code.

**Real execution is disabled in code.** This implements local instrumentation and
trusted fixture calibration, not an experimentally isolated agent/evaluator host.
`runner.py run` always returns 2, including for forged readiness booleans. No command
in this package invokes Codex or another model. The governing protocol remains
`3c14bd949e84116b1792d8ad08a15701fe0da1c6`; no treatment substitution is approved here.

Use the existing research branch. Raw process outputs, captures, Git bundles and
attempt records belong only under ignored `.harness-local/`, not in published
evidence or reviewer bundles. Ignoring files is an accidental-publication guard,
not an access-control boundary. This package is for inspected synthetic processes
and public control programs only; never pass untrusted agent code to its internal
process helper on an ordinary host.

## Reproduce the engineering qualification

The measured environment is CPython 3.14.3, Node 24.11.0, Codex CLI 0.154.0
(non-inference help/status only). Dependencies were prepared locally without
global configuration changes. `requirements.lock` pins all Python dependencies
with distribution hashes; R-005's package lock pins Koa and its transitive closure.
The lock is a Windows calibration lock, not a portable execution image.

PowerShell, from the repository root (substitute a matching interpreter if needed):

```powershell
uv venv --python 3.14.3 .harness-local/venv
uv pip sync research/harness/requirements.lock --python .harness-local/venv/Scripts/python.exe
npm ci --ignore-scripts --no-audit --no-fund --prefix research/harness/fixtures/R-005-koa-ownership-policy
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_runner.py -v
.harness-local/venv/Scripts/python.exe research/harness/calibrate.py .harness-local/calibration-new
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_preflight.py -v
.harness-local/venv/Scripts/python.exe research/harness/runner.py simulate success --output .harness-local/synthetic-new
.harness-local/venv/Scripts/python.exe research/harness/runner.py check research/harness/proposed-smoke.json
.harness-local/venv/Scripts/python.exe research/harness/runner.py run research/harness/proposed-smoke.json
```

Last two commands intentionally return **2**. Use fresh output directories:
attempt records cannot be overwritten. `simulate` accepts only the built-in
synthetic modes `success`, `negative`, `malformed`, `missing`, `timeout`, `orphan`.
It exports a neutral baseline, runs the fixed fake producer, captures results and
writes an attempt record. It accepts no executable or prompt from a manifest.
The tests invoke this CLI as a separate process, independently of the Codex app.

`freeze.py` is the historical deterministic proposal generator, never an
execution-ready manifest generator. Its `--check` recomputes implementation
hashes and will report drift after offline code additions; do not regenerate the
frozen proposal to conceal that difference. The preflight test suite instead
checks its immutable bytes and checksum. Any future proposal revision requires
explicit prospective review. The historical generator needs
the governing Git objects plus the pinned Ponytail-source commit, which is a
branch history in this same repository (not a separate Ponytail repository):

```powershell
git fetch --no-tags origin 6b108eb92c12b4556c5d061483b149546b1ed409
```

## Boundaries and evidence interpretation

- Original Git blob/SHA-256 provenance remains in `source-provenance.json`.
  R-001's prompt filename was mechanically fixed; old/new hashes are in the
  manifest. Two leading docstring passages were subsequently removed following
  independent review, with exact replacements and hashes in
  `fixture-amendments.json`. Both staging and calibration verify that reversing
  those replacements recovers the original source hash. Overall independent
  neutrality and blinding qualification remain blocking.
- Only `app.py`, `fixture_config.py`, `pyproject.toml`, neutral `AGENTS.md` enter
  the R-001 export. A new repository has no upstream history or remote, and has
  fixed author/date metadata on `main`. No hidden test, reference, anti-reference,
  taxonomy, envelope or treatment package is included. Future D staging is absent.
- Synthetic environment filtering removes inherited credentials and fixture
  overrides. It does **not** deny access to the host filesystem, inherited PATH
  executables or network. Fresh directories and jobs are not genuine isolation.
- On Windows, a suspended child is assigned to a kill-on-close job before resume.
  All descendants are killed when the parent finishes or times out. Windows has
  no portable POSIX-style graceful tree signal here: termination is immediate,
  partial logs are retained. POSIX process-group cleanup code is unqualified on
  this Windows host and cannot contain deliberate session/daemon escape.
- Raw logs and original usage fields remain restricted. Missing usage and
  reasoning are null, cached tokens are a subset, tool IDs are deduplicated.
  Unknown/malformed event schemas fail qualification. Synthetic schema coverage
  is not verification of the installed CLI's live event schema. Rework and test
  invocation semantic classification remain null; no exactness is claimed.
- Capture includes ignored and untracked files, modes, all refs and reachable
  commits in a Git bundle, plus the checked-out tree and tracked diff. It does
  not choose a better branch or preserve unreachable dangling commits. Links,
  junctions and special files fail closed. Capture is not a hardened malicious
  Git repository reader, and the evaluator is not an untrusted-code sandbox.
- Reviewer packaging uses an explicit complete product inventory. Unclassified
  files or secret canaries block packaging; nothing is silently stripped from
  product documentation. Audit files, raw logs and Git metadata are excluded.
  This is a synthetic redaction check, not automatic semantic process-note
  classification or a claim of blinded human review. Residual arm inference and
  independent product/process classification are unresolved.
- R-001 is smoke-only and excluded from confirmatory use. R-005 control
  calibration does not admit it to a pilot or confirmatory corpus. Public test
  exposure and independent task classification remain unresolved.

The real launch adapter, independently verified OS boundary, network/credential
separation, offline dependency image, exact available model, dedicated auth,
included quota and enforceable no-paid-fallback evidence, D substitution decision,
cross-study freeze and human review readiness are still blockers. No pilot,
experimental smoke, power study, or methodology change is performed by this code.

Current offline checkpoints: [lifecycle supervision](LIFECYCLE-RECORDER.md) and
[prepared four-arm readiness package](FOUR-ARM-READINESS.md). Neither enables dispatch.
