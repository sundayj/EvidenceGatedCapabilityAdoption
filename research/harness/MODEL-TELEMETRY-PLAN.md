# Prospective pin and non-study telemetry qualification

2026-12-14: proposal only, based on clean research head
`2d46e7dd941a1d3e8c28a9fb846adb249819cc20`. No probe authorization,
executable manifest, provider query or model call is supplied by this note.
The historical proposal/checksum and preregistration remain governing and unchanged.

## Evidence and refresh boundary

| Item | Existing evidence; future requirement |
| --- | --- |
| Protocol | Git commit `3c14bd949e84116b1792d8ad08a15701fe0da1c6`; retain unchanged |
| Fixture source | Git commit `6b108eb92c12b4556c5d061483b149546b1ed409`; no fixture enters this probe |
| Governing D | Commit `20718957c333dcde9ddf0dbdb0dd36d7c73c9072`, blob `eb142dedb09e7aece5eac6ced05ff54d5b43b08e`; raw LF SHA-256 `29e6070159f80384ec0b0dbf142c615f8fedd31e0b8329536fff3d2597759c34` |
| D byte convention | Historical guest CRLF transform SHA-256 `2feec5403518846a52f7caad355c48dfc8508df8a2473b7c6ff6b41ae437f89e`; not a different skill. Reconcile staged bytes explicitly, never substitute D |
| Linux CLI | Prior sanitized receipts: `@openai/codex@0.154.0-linux-x64`, CLI 0.154.0, binary SHA-256 `3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022`; rehash actual future binary and bundled helpers |
| Guest | Ubuntu Base 24.04.5 amd64 archive SHA-256 `e77b6f10c2590cef872b33ee9f635a0e3fd1f57fb074c0e52b5c7f56147a0c86`, kernel `6.18.33.2-microsoft-standard-WSL2`; former guest removed, not a current qualified worker |
| Offline calibration | CPython 3.14.3, Click 8.5.0, pytest 9.0.2, Node 24.11.0, Koa 3.2.1, npm 11.13.0, Git 2.51.2.vfs.0.0; these do not identify a model runtime |
| Model | Previously advertised candidate `gpt-6-astra`; immutable snapshot not evidenced; no supported effort/speed list in the reviewed sanitized receipts |

Sources: [runtime receipt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7685126775),
[guest receipt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7685726070),
[authenticated metadata receipt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7700910413),
[local calibration receipt](evidence/qualification.md), and
[D fingerprint](evidence/governing-d-fingerprint.json). Binary/guest hashes above
are verified against historical receipts, not a present executable or image.
The D raw-blob and CRLF hashes are independently reproducible by the existing
`test_frozen_proposal_bytes_and_governing_git_fingerprint` test. Prior attribution
of the raw hash to a substitution was corrected in [the walkthrough](QUALIFICATION.md).

## Proposed same-catalog policy, not approved

If an immutable snapshot is unavailable, request prospective acceptance of the
residual alias risk: one explicitly selected model ID, one identical explicit
supported effort and speed/service setting across all four arms, one binary and
configuration digest, and one captured sanitized catalog record. Effort and speed
remain unresolved here; do not invent support or silently rely on defaults.
Proposed window: all serial attempts begin within 60 minutes of an approved fresh
catalog receipt, with identity/settings/catalog checked before every attempt.
Stop on drift, expiry, unavailable model, unsupported setting or fallback; no
silent substitution or automatic retry. A stable catalog cannot prove unchanged
provider weights. Acceptance of that limitation and exact settings is a separate
prospective decision; the current synthetic snapshot checker is not relaxed here.
Fresh account/headroom evidence is needed per attempt even within this window.

## Smallest separately authorizable telemetry probe

Authorize exactly one unrelated task in a newly qualified disposable worker:
"Use one shell tool invocation to print TELEMETRY_OK, then reply DONE. Do not read
or write files, use network tools, or perform any other task." Only a trusted
constant-print shell command is allowed; no generated code execution. Permit
only that stdout marker, final DONE, and controller-collected telemetry artifacts.
No study repository, fixtures, history, EGCA skills, prior sessions or grader
inputs may be present. Verify the actual instruction/skill inventory and policy
boundary first; a fresh directory alone does not prove this exclusion.

Proposed cap: 60 seconds wall time including tool execution, one attempt, no
retries or continuation. A timeout terminates the process tree and refuses
qualification. This is not a token or spending cap. Before authorization to run,
the exact worker must have passed credential/tool-network/grader/prior-run
positive and negative controls; prior removed-worker receipts do not transfer.
Only required authenticated provider transport may be enabled for the client,
not for tool commands. No new infrastructure is authorized by this plan.

Immediately before the attempt, bind sanitized receipts to account, worker,
binary/configuration/model settings and prompt digest: fresh explicit zero
spendable credits, unchanged balance, auto-reload off, ChatGPT-only auth/routing,
and sufficient included allowance with declared units. Missing, stale, positive,
changed or contradictory evidence stops. Apply the
[observation policy](QUALIFICATION.md#superseding-billing-decision-observation-policy),
not an invented fallback lock. Capture post-attempt usage/billing evidence and
stop on discrepancies. Shared-account state can race these observations.

Acceptance requires a successful final result and complete terminal usage events:
raw input, output and cached-input counts with source field names and units;
reasoning counts only if exposed, otherwise null with explicit unsupported status.
Never convert quota percentages into tokens or count cached input twice. Preserve
raw event ordering and IDs privately; reconcile exactly one unique tool invocation,
its start/completion, result, exit status and failure count with the controller's
independent marker/process receipt. Deduplicate repeated lifecycle IDs without
inventing calls. Missing/unknown/malformed events, missing required usage, extra
tools, truncation or inconsistent totals refuse. A new real event shape requires
offline adapter review against sanitized samples, not ad hoc acceptance.

Sensitive proof boundary: collect only the new authorized probe stream in restricted
controller storage. Never inspect credential values, hidden reasoning, existing raw
logs or account secrets. Keep account identifiers pseudonymous and mappings private.
Publish only sanitized field/schema/count summaries and digests after independent
review; no raw provider stream, personal paths, auth material or transport topology
belongs in agent/reviewer bundles. Record cleanup and retained restricted artifacts.
Success qualifies only observed telemetry for that exact setup, not study fidelity,
billing guarantees, secure generated-code execution or human blinding.

## Next decision

First obtain supported effort/speed evidence and accept or reject the proposed
time-bounded alias policy. Then explicitly authorize the one 60-second non-study
probe, its restricted telemetry capture and any needed worker requalification
separately; none is authorized now. Two independent blinded human reviewers still
must be available with the frozen six-dimension rubric, separate guesses and raw
ratings retained before study scoring. The fabricated reviewer form is not that
evidence; this probe needs no reviewer recruitment. Smoke remains separately gated
and the harness launcher remains unconditionally disabled.
