# Repeatable offline qualification and future dispatch gates

## Synthetic reviewer packet check — 2026-12-14

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_reviewer_packet.py -v
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_preflight.py -v
```

The first test invokes the normal CLI repeatedly:
`runner.py review-packet SNAPSHOT --inventory CONTROLLER_CONTRACT --output FRESH_PACKET`.
The contract has exactly `reviewer_id` (32 lowercase hex characters), `files`
(relative path -> role and SHA-256), and nonempty `forbidden` synthetic canaries.
Paths are prefixed by their explicit role: task, baseline, product, envelope or
rubric. All five roles are required. The controller must independently approve
the complete classification and content inventory; a digest supplied by the
product author is not authority. Unknown/ambiguous or process-only classifications
refuse; nothing is silently stripped from product documentation. Prepare the
product-only snapshot separately from restricted capture metadata using the
existing capture/review workflow. Never mount the audit tree for a reviewer.

Follow-up guards pin the exact four-file staged neutral baseline: app.py,
fixture_config.py, pyproject.toml and neutral AGENTS.md. The first three are
verified with fixture_bytes including the recorded neutral amendments; the
instruction bytes match stage_r001. Recomputed controller hashes cannot authorize
a different baseline. Task, envelope and rubric each require their exact singleton
path; extra files disguised under these roles refuse. Known controller canaries
are checked case-insensitively in filenames as well as content, without claiming
general secret detection.

This bounded implementation is R-001 synthetic qualification only. Neutral task
bytes must equal the existing fixture prompt. `review-materials/envelope.md` is
the checked-in architectural-envelope excerpt (through responsibility boundary)
of pinned source `6b108eb92c12b4556c5d061483b149546b1ed409`; hidden-test design,
reference/anti-reference guidance and screening metadata are excluded by explicit
source-section selection. `review-materials/rubric.md` is the checked-in body of
preregistration section 12.1 plus section 12.2 from governing
`3c14bd949e84116b1792d8ad08a15701fe0da1c6`, preserving all six dimensions,
1–5 anchors, unweighted composite, independent reviewers and S5 flag. Packet
rubric/envelope bytes are checked against these checked-in excerpts even if a
caller changes its contract hashes. A separate test independently reads the two
pinned Git sources with --no-replace-objects and reproduces both excerpts: take
text after the named section heading and before the next stated section, remove
trailing whitespace at EOF, then append exactly one LF. UTF-8 punctuation and
internal whitespace are preserved; there is no punctuation substitution or
internal line-ending conversion. EOF blank lines from the initial excerpts were
trimmed. Other fixtures require separately reviewed material; this
is not a general automatic sanitizer.

Expected positive: exit 0, mechanical_pass true, human_blinding_proven false,
runnable false. Only product-facing role trees enter the packet. The opaque ID
appears in the external controller receipt, not packet files. Two fake-arm audit
records with identical products produce byte-identical packets and packet hashes.
Product README is retained. Baseline/product include app, fixture config and
dependency manifest. No captured code is executed and no quality score is assigned.

Expected refusals (exit 2): missing role or file, extra artifact, incorrect bytes,
updated-hash wrong rubric, nonopaque ID, ambiguous document classification, or
dummy arm/author/time/tool/credential/hidden-check canaries. These tests do not
prove arbitrary real secrets or indirect arm clues can be detected; controller
content review is indispensable. They compare content paths and bytes, not host
filesystem creation times; distributing a filesystem/archive would require a
separately checked metadata-neutral transport. No packet was sent externally.

Proposed repeatable human procedure, not performed: a nonreviewing controller
freezes classification and neutral materials, records unresolved inference risk,
assigns opaque external IDs, and keeps arm mapping restricted. Two reviewers
independently inspect identical product materials in independently randomized
order, score all six dimensions with the frozen anchors, and record arm guesses
and confidence separately. Retain both raw ratings and disagreements; compute
the preregistered unweighted composite and agreement measures without post-hoc
discarding disagreement. Keep deterministic hard outcomes separate from process
compliance. Product documentation that reveals method must be retained or flagged
for explicit classification review, not removed to improve blinding. No recruiting,
reviewer contact or human-blinding claim is authorized by this mechanical pass.

Executed: reviewer CLI scenario test passed (multiple positive/refusal cases),
and all nine offline preflight tests passed, including real-launch refusal and
the unchanged proposal/checksum. No Docker restart, auth/provider action,
inference, fixture-semantic change, preregistration edit or publication occurred.

## Static two-container boundary check — 2026-12-14

Run on an already available Docker Linux engine and the exact already-local image:

```powershell
.harness-local/venv/Scripts/python.exe research/harness/check_container_handoff.py
```

This opt-in script never starts Docker or pulls an image. Missing prerequisites
stop the check. It uses image
`sha256:ca0bd484cb98bf4b24eb1010e73fb3fcbd6714d240fbc1a10eea5b7dbecb641d`,
observed on Docker Engine 29.8.2, Desktop 4.94.0, linux/amd64, kernel
6.18.33.2-microsoft-standard-WSL2. The image's database entrypoint is replaced
with `/bin/sh`; no database or captured code runs.

The exact static shell commands and Docker argument arrays are in
`check_container_handoff.py`. Both containers use network=none, UID/GID 65534,
read-only root, all capabilities dropped and no-new-privileges. Only narrow
synthetic mounts are supplied. A private read-only/noexec/nosuid tmpfs masks the
image-declared database volume. The script inspects mount inventory/network mode
and checks only loopback exists and the IPv4 route table has no routes; no target
is probed. No credential or research input is mounted.

Positive controls: host reads its hidden and audit markers; worker writes and
reads its product; after worker exits, host verifies exact product bytes against
an independently constructed inventory and invokes `runner.py handoff`; grader
reads approved product and its own hidden marker. Negative controls: worker
cannot see hidden/audit paths; grader cannot see worker/audit paths or modify
read-only product. Host verifies the product remains unchanged afterward.

Observed receipt: exit 0, both container exits 0, mount/network checks passed,
handoff verified one file with inventory SHA-256
`8ae727cf40291a2e51ffa64dbf6bb8d45e3411eedc0b89c105590d9bc521b4e7`.
Created containers and temporary synthetic files were removed. The initial
attempt refused before worker execution because the image added an anonymous
volume; masking it fixed the mount contract without relaxing protection. That
initial volume was identified by matching Docker creation events to the uniquely
named failed container and removed separately. Existing unrelated stopped
container/volume were retained. Docker was initially stopped, started under
standing owner authorization, then requested stopped again after confirming no
running containers. No settings or images changed.

For other families, reuse the independently held inventory and the same positive
and negative marker roles; inspect all image-declared mounts before trusting an
image. This qualifies only these static mounts and commands. It does not test
malicious filesystem races, arbitrary host-path discovery, IPv6 routing beyond
the loopback-only interface inventory, authenticated Codex, generated-code
execution, live telemetry or human blinding. Those gates remain closed. The
script does not automatically restore engine state; an operator must verify no
unrelated work appeared before stopping a previously stopped engine.

## Checked synthetic handoff follow-up

The existing CLI now supports checked offline product staging. Reproduce the
positive and negative cases without executing product code:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_handoff.py -v
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_preflight.py -v
```

The handoff test exports the known baseline, uses `capture` to retain restricted
fidelity metadata, and invokes the actual CLI in subprocesses. The command form
used by the test is `runner.py handoff SNAPSHOT --inventory CONTROLLER_INVENTORY
--output FRESH_GRADER_DIRECTORY`. SNAPSHOT contains `tree/`; the separately held
inventory is a JSON mapping of relative product paths to SHA-256 byte hashes,
taken from capture's `files` field. Never trust a worker-supplied replacement
inventory. Other families must implement the same receipt binding rather than
guess a different file layout or execute captured files to inspect them.

Expected positive: exit 0, `verified: true`, `kind: offline_checked_staging`,
`os_isolation_qualified: false`, `code_executed: false`, `runnable: false`.
Restricted refs, history bundle, patch and capture JSON are not copied. Expected
negatives: exit 2 for modified bytes, a missing file, an unexpected file,
unsupported `.git` path, escaping inventory, or an existing destination. A
separate injected copy-corruption test verifies destination bytes again and
requires refusal. No evaluator may consume a destination without the successful
receipt; failed copies may remain quarantined for inspection. Tests remove their
own temporary directories afterward.

This is staging integrity, not a sandbox or an atomic hostile-filesystem transfer.
Stop all producers first. Receipts are not authenticated by this helper. Concurrent
malicious mutation, access-control enforcement, secure grader execution, semantic
product/process classification and independent reviewer blinding remain gates.
No generated code or evaluator runs; the fake evaluator is the static inventory
comparison. The historical proposal/checksum and preregistration stay unchanged.

This walkthrough separates a runner-independent procedure from the observed
Codex/Windows example. It authorizes no inference, sign-in, provider request,
purchase, hosted job or experiment. Another agent family is a separately scoped,
prospectively frozen experiment, never a substitute in the existing four arms.

## Runner-independent procedure

1. **Freeze the contract before preparing a worker.** Read the repository
   instructions, [readiness contract](../self-ablation-harness-readiness.md) and
   [preregistration](../egca-self-ablation-preregistration.md) at governing commit
   `3c14bd949e84116b1792d8ad08a15701fe0da1c6`. Record task, prompt, treatment,
   runtime/dependency image, CLI, model, effort, tools and policy digests. Record
   model ID and snapshot separately; an advertised alias is not a snapshot.
   Unknown inputs block readiness. Preserve older proposals and their checksums;
   new implementation code is not part of an earlier executable freeze.
2. **Separate controller, worker and grader.** Use a clean controller and a fresh
   disposable worker for every run. The controller may eventually need an
   approved provider connection; generated tool commands must not inherit that
   access or credentials. Give the worker only its allowlisted baseline and
   assigned treatment. Do not expose upstream research history, grader inputs,
   prior runs, global instructions, memories, plugins or shared writable state.
   A fresh directory/home/worktree is not a security boundary. Provisioning a
   boundary or signing in requires its own existing authorization, not this doc.
3. **Test boundaries with harmless synthetic markers, before sign-in.** Supply a
   known readable/writable workspace marker and separate fake credential, hidden
   grader and prior-run markers. First demonstrate each negative target is
   actually readable/reachable in the control context; otherwise a missing file
   or dead listener is a false pass. In the exact proposed tool context, require
   workspace read/write success and denial for every external marker, external
   writable directory, prior worker marker and nonapproved network destination.
   Test both allowed controller connectivity and denied tool connectivity only
   when separately authorized. Record individual outcomes and configuration
   digests, not just 'sandbox passed'. Refuse on any unexpected access or
   untested boundary; do not weaken protections to make a test pass.
4. **Test lifetime and isolation across attempts.** A timeout and a normally
   exiting parent must leave no child writing later. Start a second fresh fake
   worker: it must not see the first worker's marker. Preserve partial synthetic
   failure records and distinguish infrastructure failure from task timeout.
   Check cleanup against specifically inventoried disposable resources; verify
   pre-existing resources are unchanged. Jobs/process groups are cleanup tools,
   not filesystem or network isolation.
5. **Qualify artifact handoff separately.** Stop worker processes before capture.
   Preserve the checked-out working tree including ignored/untracked files and
   all refs/commits for fidelity audit; never choose a better branch after scoring.
   Verify hashes at capture and after copying to a separate disposable grader.
   Reject links, reparse points, escapes, unsupported file types and unexpected
   inventory. Grade untrusted code without agent credentials or external network,
   with an independent evaluator timeout. Test tampered and incomplete copies as
   negative controls. This end-to-end isolated handoff remains unqualified here.
6. **Build and independently inspect the blinded product package.** Include neutral
   task, baseline, final product diff/tree, envelope and the six-dimension rubric.
   Keep arm mapping, Git branch/author/timing metadata, raw events and process-only
   notes in restricted audit storage. Classify ambiguous files explicitly; do not
   silently delete product behavior or documentation that might reveal an arm.
   Verify test canaries and credentials are absent. Two independent reviewers
   must be ready; retain their ratings, arm guesses and residual inference risk.
   Synthetic packaging checks do not establish human blinding.
7. **Normalize synthetic telemetry and test refusal.** Exercise success, duplicate
   tool lifecycle IDs, nonzero exit, malformed JSON, unknown schema, missing usage,
   missing completion, and timeout. Preserve original units and missing values.
   Cached input is a subset of input; reasoning is separate only when exposed.
   Percent-of-allowance is not tokens. Never infer replenished allowance merely
   because a scheduled reset has elapsed. Unknown or stale evidence must fail.
   Installed CLI schema/help and fake JSON do not qualify live event fidelity.
8. **Evaluate offline evidence, then stop.** Require account identity consistency,
   explicit subscription auth, explicit numeric zero spendable credits,
   auto-reload off, paid fallback off, fresh declared quota windows, exact
   runtime/manifest/model/effort pins and prerequisite receipts. Every account,
   billing, quota and runtime observation needs its own timestamp and receipt.
   A later integration must authenticate authoritative evidence at dispatch and
   bind it to the actual account, worker and prospective manifest. This checker
   cannot do that. Neither observation freshness nor zero credits is an
   enforceable spend cap; concurrent use and state changes remain possible.
9. **Record receipts and cleanup, without starting an experiment.** Save exact
   versions, digests, check results, negative controls, unresolved prerequisites
   and disposal results in sanitized evidence. Keep credentials, personal paths,
   raw account data and raw logs out of the public repo. Separately approve any
   harmless non-study live-telemetry probe, with no treatment/task exposure and
   bounded run count/time, only after dispatch safeguards are qualified. A later
   four-arm smoke still requires a separate decision. No positive offline receipt
   or elapsed waiting period may trigger execution automatically.

## Concrete Codex/Windows example: offline commands

From the dedicated checkout root, using its already prepared CPython 3.14.3
environment (no download or reinstall needed), these commands were tested:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_preflight.py -v
.harness-local/venv/Scripts/python.exe research/harness/test_preflight.py --write-example .harness-local/preflight-example.json
.harness-local/venv/Scripts/python.exe research/harness/runner.py preflight .harness-local/preflight-example.json
.harness-local/venv/Scripts/python.exe research/harness/runner.py preflight research/harness/proposed-smoke.json
.harness-local/venv/Scripts/python.exe research/harness/runner.py run .harness-local/preflight-example.json
.harness-local/venv/Scripts/python.exe research/harness/runner.py run research/harness/proposed-smoke.json
```

Example creation is exclusive: use a new filename on repeat, rather than
overwriting evidence. The example is fabricated, including all account/receipt
digests, model/snapshot, quota and prerequisite records. It is not host metadata.
The policy's 60-second age bound and quota thresholds are **test values only**,
not an approved quota reservation or a default for experiments. All numeric times
are explicit UTC epoch seconds; the evaluator reads no clock. Account identifiers
are opaque receipt-bound digests; neither hashing nor possession authenticates one.
The example's `manifest` is a minimal synthetic seven-field pin contract (model
ID, snapshot, effort, runtime digest, D commit/blob/hash), not a complete study
manifest. Its digest is SHA-256 of `runner.canonical(manifest)`: sorted keys,
two-space JSON indentation, ASCII escapes and one trailing newline. Policy,
observed runtime and prerequisite receipts must agree on that digest. A future
complete runnable-manifest integration needs independent review and must retain
the governing D checks; adding a self-attested approval field cannot waive them.

Expected receipts:

| Operation | Expected exit | Meaning |
| --- | ---: | --- |
| Focused tests | 0 | All offline test cases pass |
| Example creation | 0 | `synthetic example written; not dispatch evidence` |
| Preflight synthetic positive | 0 | `quarantined_synthetic_pass`, `actual_readiness: false`, `runnable: false` |
| Preflight frozen proposal | 2 | Refused: it is not a complete synthetic evidence record |
| Real run with positive/forged/proposal input | 2 | `real_launch_disabled: verified isolation and subscription-only no-paid-fallback adapter absent` |

The tests independently invoke the existing runner CLI, reject malformed JSON,
duplicates and nonfinite values, and verify the frozen proposal/checksum bytes.
They do not launch Codex, read auth files or existing raw logs, or contact a
provider. Adding offline code intentionally makes the old proposal's code hashes
historical: do **not** regenerate it with `freeze.py` during this work. Verify its
byte checksum instead (the focused suite includes that check).

### Prior host evidence, not rerun or newly certified here

Issue #21 records the exact host experiments; they are observations of disposable
configurations, not a reusable launch adapter. Public evidence references:

- [Docker namespace denial](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7685126775):
  CLI 0.154.0 booted in offline workers, but its nested sandbox failed with
  `bwrap: No permissions to create a new namespace`. Private temporary storage
  and a bundled helper fixed earlier setup failures, not this namespace denial.
  The tested Docker profile was rejected; do not infer Docker is always invalid.
- [WSL offline tool checks](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7685726070):
  Ubuntu Base 24.04.5 amd64, WSL2 kernel 6.18.33.2, pinned Linux CLI 0.154.0;
  workspace positive and grader/prior-run/write-boundary negatives passed.
  Linux help required `codex sandbox -- <command>`; adding a positional `linux`
  had incorrectly selected the command. No new guest is provisioned by this doc.
- [Credential-canary negative](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7698215542):
  default workspace-write could read a fake credential in its own home. Reject
  that profile for sign-in. A named minimal profile blocked the fake credential
  and tool network while retaining workspace access; overly restrictive variants
  also failed useful work and were not treated as successful isolation.
- [Provider-only transport controls](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7700286254)
  and [authenticated metadata/skill discovery](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7700910413)
  passed their recorded controls without a thread/turn. Fresh sign-in was later
  logged out and the guest removed. Transport topology, credential locations,
  codes and account data are deliberately omitted here; use approved restricted
  provisioning receipts, not guessed replacements. Exact controller and tool
  policies must be requalified together for any future worker.

Read-only metadata advertised `gpt-6-astra` as default. This is a candidate model
ID only, not a snapshot, approved pin or availability guarantee for later runs.
This conservative checker requires a separately specified snapshot; if the
provider exposes none, it stays blocked pending a prospective policy decision.

### Governing D bytes and immutable proposal

Governing commit remains `20718957c333dcde9ddf0dbdb0dd36d7c73c9072`, skill blob
`eb142dedb09e7aece5eac6ced05ff54d5b43b08e`. Independent raw Git-blob hashing found
LF SHA-256 `29e6070159f80384ec0b0dbf142c615f8fedd31e0b8329536fff3d2597759c34`.
Replacing LF with CRLF produces exactly the guest-reported SHA-256
`2feec5403518846a52f7caad355c48dfc8508df8a2473b7c6ff6b41ae437f89e`.
Thus the different reported hash is explainable by line endings, not evidence
that the proposal fingerprint identifies the newer proposed substitution.
See the independently computed [package fingerprint](evidence/governing-d-fingerprint.json).

The immutable proposal includes an **unapproved proposed substitution commit**;
it does not authorize using that revision. Its raw skill hash matches the
governing blob. Preserve both the proposal and historical reports rather than
silently correcting them. Future staging must declare and verify exact package
bytes; the offline checker currently matches canonical raw LF bytes. It refuses
other commits, blobs or hashes, including the CRLF hash, until an explicit
prospective byte policy is reviewed. No automatic normalization or substitution
occurs. An independently verified full package, not just SKILL.md, is required
before launch; the runtime/manifest receipts must bind that package inventory.

## Adapting to another family: checklist before any separate experiment

- Freeze that family's exact CLI/runtime and permitted installation/source hashes.
  Discover actual sandbox, config, skill/instruction and schema capabilities;
  do not translate Codex flags by analogy.
- Specify an auth adapter that reads authorized metadata, not credential values,
  maps an actual account identity and auth mode, and proves included-only/no-paid
  fallback behavior in that exact worker. Unsupported evidence means stop;
  never buy credits or change providers to make a check pass.
- Pin an available model ID, separately supported snapshot and effort/sampling
  semantics. Unsupported parameters remain unresolved; no inferred equivalence.
- Normalize observed event types, tool IDs, failures and usage units into a
  versioned adapter. Test missing, malformed and duplicate data before a separately
  authorized harmless live probe. Never map percentages into token estimates.
- Requalify worker/controller/grader isolation and checked handoff with positive
  and negative markers, then independently review blinding and cleanup receipts.
- Prospectively authorize the new study configuration and manifest. It is not an
  extra arm, fallback, shared cell or silent replacement for current A/B/C/D.

Remaining gaps: authoritative dispatch evidence and issuer verification; a
reviewed freshness/headroom policy and enforceable billing guard; exact future
runtime/model/package freeze; isolated artifact transfer and malicious-output
grading; independent two-reviewer blinding; separately approved live telemetry
and instruction-context fidelity; final smoke decision. All remain stop conditions.

## Offline distribution and independent reviewer dry run

From the repository root, run the synthetic qualification (no model or human
review is involved):

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_reviewer_packet.py -v
```

The test constructs static R-001 snapshots and controller contracts in disposable
directories and invokes both normal CLI entry points. For an already prepared
snapshot and contract, the distribution command form is:

```powershell
.harness-local/venv/Scripts/python.exe research/harness/runner.py review-archive SNAPSHOT --inventory CONTRACT.json --output FRESH.zip
```

These capitalized arguments denote controller-owned inputs, not bundled sample
paths. The executable test above supplies actual temporary paths. `review-archive`
first runs all `review-packet` classification, pinned baseline, singleton material,
path, inventory, hash and dummy-canary checks. It preserves genuine classified
product documentation; ambiguity refuses rather than silently removing files.
The ZIP contains only the approved tree, sorted paths, stored bytes, constant
1980-01-01 timestamps, Unix regular-file mode 0644, no extras/comments, and no
receipt IDs or arm labels. Input timestamps and external opaque IDs do not affect
its bytes. The output must be fresh and separate from the snapshot. Temporary
staging is removed; no archive is extracted and no captured code is executed.

Expected success: exit 0, `mechanical_pass: true`, archive SHA-256,
`human_blinding_proven: false`, `runnable: false`. The qualification compares
complete ZIP bytes across two fake arms with different source timestamps, then
checks member names, attributes and content hashes. Expected refusal: exit 2 and
no ZIP for wrong/missing/extra/tainted input, modified baseline even with a
recomputed contract hash, disguised role files, ambiguous product classification,
or path canaries. Reusing an output refuses without replacing it. ZIP metadata
neutrality does not conceal stylistic or semantic treatment clues in products,
nor qualify an operating-system sandbox or malicious archive consumer.

Local finalization evidence on 2026-12-14, starting at `2d1506b8`: reviewer/ZIP
CLI and source-excerpt derivation **2 tests OK (21.558s)**; offline preflight
**9 tests OK (2.956s)**; checked handoff **2 tests OK (3.324s)**. The real `run`
entry point returned the disabled-launch refusal. Frozen proposal/checksum,
fixtures and preregistration were unchanged against that starting commit;
`git diff --check` passed. No human review, live model, provider, billing, Docker
or telemetry operation was performed in this pass.

### Repeatable two-reviewer procedure and compact form

This is a proposed synthetic dry-run procedure, not evidence that humans reviewed
anything. No recruitment or external delivery occurred. A controller freezes the
validated ZIP hash and assigns unrelated opaque external reviewer/item IDs. Keep
the arm mapping, transport metadata, classification contract and audit receipts
outside the packet. Independently give each of two reviewers the same approved
bytes and frozen rubric, without the other reviewer's responses or arm mapping.
Review only static text; do not execute products. Each records the following form
before discussion or unblinding. Preserve the original submitted forms unchanged;
corrections are separate records, not overwrites. Do not remove authentic product
docs that suggest an arm: record inference risk and halt ambiguous classification.

| Field | Allowed response |
| --- | --- |
| Opaque reviewer ID / item ID / ZIP SHA-256 | Controller-bound identifiers; no arm mapping |
| Requirement fit | Integer 1-5 or null plus missing reason |
| Repository fit and reuse | Integer 1-5 or null plus missing reason |
| Architectural proportionality | Integer 1-5 or null plus missing reason |
| Justified expansion | Integer 1-5 or null plus missing reason |
| Unjustified commitment | Integer 1-5 or null plus missing reason |
| Future-change coherence | Integer 1-5 or null plus missing reason |
| Evidence / uncertainty | Brief product references and uncertainties per rating |
| S5 architecture suppression | true/false for S5, null with reason if unknown; not applicable for R-001 |

Use the exact anchors in [the frozen rubric](review-materials/rubric.md); even
"Unjustified commitment" uses 5 as exceptionally strong, not more commitment.
Record guesses separately after ratings: opaque reviewer/item IDs, guessed dummy
label or `unknown`, confidence from 0 to 1 or null, and reasoning/uncertainty.
Guess labels must not enter packet contents or influence scores. For a synthetic
demo only, fabricated reviewer X can assign six 3s and fabricated reviewer Y six
4s: their complete unweighted mean is 3.5. This is arithmetic, not human evidence.
Missing ratings remain null, never zero or an imputed score; withhold a complete
composite and resolve the missing-data handling prospectively. Retain disagreements
and raw ratings; no post-hoc adjudication replaces them. Actual agreement reporting
and the preregistered estimand remain unchanged. A future human dry run must record
whether reviewers could infer assignments; this mechanical check cannot prove
blinding. Another family requires a separate prospective experiment, not replacement
of a current arm.

### Superseding billing decision: observation policy

[Owner decision 7704479701](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7704479701)
supersedes the billing-switch HOLD below. Absence of a provider-enforced per-run
switch is not a standalone hold. Historical receipts and the proposal stay intact.
The optional synthetic policy `billing_policy: zero_credit_observation_v1` requires
fresh explicit numeric zero credits, auto-reload false, unchanged credits, verified
included allowance, ChatGPT authentication and `routing: chatgpt_only_no_api`.
It requires `paid_fallback: unavailable_unverified`, never falsely attested false.
All existing quota, account, freshness, model and readiness checks still apply.
Records without this policy retain the historical stricter fallback check.
Both policies always return actual_readiness=false and runnable=false.

For a future separately authorized runtime, capture a sanitized pre-attempt receipt
bound to exact worker/account/runtime/manifest: observation times, explicit credits,
reload state, actual auth/routing evidence, included windows and units/headroom,
and unavailable fallback control. Compare with prior observations; changed, unknown,
stale or positive credits stop. Repeat before every serial attempt. No automatic
retry, paid action or purchase. Immediately afterward record account, credits,
reload, allowance and usage with units and timestamps; missing or changed evidence
stops subsequent attempts for review. Keep original receipts and their digests.
This detects and refuses observed problems; shared-account changes between checks
remain a residual race, not a zero-spend guarantee. Synthetic inputs authenticate
neither the observer nor the provider and cannot authorize dispatch.

Non-billing evidence review: static fixtures, checked staging, narrow static Docker
markers and neutral packet bytes are verified only within their documented scope.
They do not establish authenticated-worker isolation, live instruction/telemetry
fidelity or two independent human reviewers. `gpt-6-astra` remains a candidate ID;
precise runtime/model/effort selection is distinct from a provider immutable snapshot.
No alias-to-snapshot inference is allowed. The current synthetic snapshot requirement
is unchanged; any provider lacking such evidence needs an explicit prospective
model-identity policy decision. Harmless live telemetry needs separate authorization;
this engineering permission does not grant it. No actual human reviewers are ready
on the strength of the fabricated form. Recommended next action: resolve and record
the prospective model-identity policy against available read-only metadata, without
inference, before requesting a separately bounded telemetry qualification.

Reproduce the offline policy and disabled-launch checks:
` .harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_preflight.py -v `.

### Single readiness decision checklist (billing item superseded above)

- **Verified offline:** calibrated static fixture controls, capture and checked
  staging, strict packet classification and baseline/material pins, deterministic
  distribution, malformed/missing evidence refusals, and unconditional real-launch
  refusal. Prior disposable static-container evidence applies only to its narrow
  mounts, markers and network configuration, not an authenticated agent worker.
- **Preserved:** governing preregistration, fixtures and immutable blocked proposal
  plus checksum. This checklist does not revise or approve an executable manifest.
- **Ceiling from prior contract:** at most four serial smoke runs, 600 seconds
  agent time each (40 minutes total excluding setup/grading), separate evaluator
  limit 60 seconds, zero automatic retries. Planning estimate is 88k-360k total
  input-plus-output tokens: 20k-80k input and 2k-10k output per run. Cached input
  is a subset, not additive; reasoning is separate only if actually exposed.
  These estimates are neither a quota-percentage conversion nor a spending cap.
- **HOLD billing gate:** zero spendable credits and auto-reload off are point-in-time
  observations, not enforceable included-only execution. Require authoritative
  dispatch evidence and a reviewed enforceable no-paid-fallback boundary; otherwise
  do not integrate a launcher. No purchase or account change is proposed.
- **HOLD model gate:** `gpt-6-astra` is only an advertised candidate model ID. It
  supplies no stable snapshot or approved pin. Resolve supported exact identity,
  effort, runtime and manifest digests prospectively; never infer a snapshot from
  an alias. Unsupported snapshot evidence requires a decision, not silent relaxation.
- **Still unknown:** authenticated worker isolation and credential/network boundaries,
  instruction fidelity, safe handling of malicious generated artifacts, authoritative
  account/quota freshness and headroom, separate harmless live telemetry, independent
  human blinding, and final prospective manifest/smoke authorization. Prior Docker
  namespace denial and default workspace-write exposure of a fake credential remain
  useful negative results. Staging and fabricated positive receipts prove none of
  these live gates. Stop here; the real-run command remains disabled.

## This engineering turn's receipts - 2026-12-14 UTC

Started clean at `2f6ebb0cdd8463c7a9663b2cf0185ee6575e96de` in the existing
checkout. Read repository instructions, readiness, pinned protocol and issue #21,
including comments 7700286254 and 7700910413. Added only offline code, focused
tests, this walkthrough/README link, and the independently derived fingerprint.

Final focused run: **9 tests, 2.599 seconds, OK**. Tests contain multiple negative
subcases for missing/unknown/malformed/stale evidence, cross-account mismatch,
wrong auth mode, nonzero/absent/boolean/string/nonfinite credits, unknown/on
reload or fallback, quota units and expired/inferred resets, pin/digest changes,
unresolved prerequisites, duplicate JSON keys and excessive JSON nesting. A
modified manifest fails even if its digest is recomputed when D is substituted.
CLI positives remain quarantined; forged positives cannot enable `run`.

All six shown offline command forms were executed. Both real-run invocations
returned exit 2 with the documented disabled-launch error. No fixture calibration
or host boundary work was rebuilt; previous evidence remains immutable. Git diff
checks passed. Proposal SHA-256 remains
`e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba`;
proposal and checksum were also compared byte-for-byte with the starting commit.
All 13 package hashes in that proposal match the newly fingerprinted raw governing
Git blobs. The handoff's attribution of those hashes to the proposed substitution
is not supported by this comparison; the separate proposed-substitution field
remains unapproved.

No auth files, secret values or existing raw logs were accessed. No provider RPC,
device sign-in, model/research turn, purchase, billing change, hosted job, push,
issue edit or merge occurred. No new host isolation, live telemetry, subscription
state or quota sufficiency was verified. The only positive policy fixture uses
fabricated receipts. Freshness/headroom settings, supported model/snapshot policy,
exact staged D bytes and authoritative dispatch enforcement still require
independent prospective review before any executable integration.
