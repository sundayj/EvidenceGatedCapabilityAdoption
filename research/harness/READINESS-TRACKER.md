# EGCA self-ablation readiness tracker

**Decision: exact-marker diagnostic RETIRED; HOLD four-arm execution. GO for
offline study-relevant qualification only.** Updated 2026-12-19 against
research base `b2f1343bc5734b6d4d712cc89db491c737b104df` (E42 pinned native schema review; execution hold retained).

This is the single gate index for [issue #21](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21).
It links the evidence and next decisions; it does not replace the
[readiness contract](../self-ablation-harness-readiness.md), frozen
[preregistration](../egca-self-ablation-preregistration.md),
[four-arm readiness](FOUR-ARM-READINESS.md),
[common settings](COMMON-SETTINGS-DECISION.md) or
[native diagnostic contract](NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md).
Later, more specific reviewed evidence supersedes earlier observations only
within its demonstrated scope. No checklist entry authorizes execution.

## Evidence anchors

| Reference | Verified scope |
| --- | --- |
| E1 — [Linux qualification at e8414082](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/commit/e8414082ad2dfaf494fa8037c3415485cfaaafc1), [issue receipt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7785494305) | 17/17 synthetic cases and 16/16 focused regressions, 13/13 LF source hashes, one-submission/refusal and process/relay cleanup in the isolated personal Linux guest. Published tree identical to owner-tested 85110f4cf434b1eb69f2d999dab84f797be58b76. Not native or authenticated-route evidence. |
| E2 — [Lifecycle recorder review](LIFECYCLE-RECORDER.md), [diagnostic contract §1](NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md#1-question-evidence-and-scope) | Historical Windows 19/19 and 55/55 at ea6f6f5ad0e942011834366fb1a14a40394e8343, not rerun at E1. Retains Linux partial failures, teardown reproduction, and exact timeout-only supervisor diagnostic exception; final qualified run does not erase them. |
| E3 — [Prospective native contract at 3e154e65](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/blob/3e154e655989f963e375509915c409ecdb5b91c0/research/harness/NATIVE-TELEMETRY-DIAGNOSTIC-CONTRACT.md), [issue receipt](https://github.com/sundayj/EvidenceGatedCapabilityAdoption/issues/21#issuecomment-7789216547) | Reviewed non-executable proposal: exact existing controller seam, 12-file source closure and hashes, success inventory, specific gaps, one-turn/60-second limit and stop contract. Source pin is not installed-runtime attestation. |
| E4 — [Four-arm readiness](FOUR-ARM-READINESS.md), [common settings decision](COMMON-SETTINGS-DECISION.md) | Frozen treatment/task/proposal provenance and prospective common contract, planning ceilings, remaining study readiness. No approved settings freeze, study or capacity receipt. |
| E5 — [Consumed outcome](TOY-INSTRUMENTED-OUTCOME.md), [postmortem](TOY-ATTEMPT-POSTMORTEM.md), [staging negative](evidence/telemetry-staging-20261214.md), [hook review](HOOK-OBSERVATION-REVIEW.md) | Historical attempts remain consumed: first unknown furthest phase, second thread acknowledged and turn flushed but no durable turn acknowledgment. Non-marker command was executable, bundled skills discoverable, and no private hook receipt channel was qualified. Historical controls are not fresh pins. |

## Historical native diagnostic gates (retired, no activation)

Statuses: **QUALIFIED** = evidence meets this row's stated scope; **BLOCKED** =
a specific missing prerequisite or verification; **UNOBSERVED** = outcome not
yet obtained; **PENDING** = next decision not made; **RETIRED** = owner discontinued the proposed diagnostic, not a passed or waived safeguard. HOLD is the overall
decision, not a gate pass. Dependencies are prerequisites for closing a gate,
not necessarily for drafting or reviewing its offline evidence.

| Gate | Acceptance criterion | Status | Depends on | Evidence | Next action |
| --- | --- | --- | --- | --- | --- |
| N1 — Offline launcher seam | Actual launcher with fake server binds both response/event orders only after matching acknowledgment, refuses missing/malformed/conflicting IDs and journal/trailing output failures; held stdout and stalled children time out and leave no survivors or second send. | QUALIFIED (E1 Linux revision only) | — | E1, E2 | Reuse; no blanket rerun. Requalify affected cases only when a change invalidates evidence. |
| N2 — Distinct future controller contract | Independent review of non-executable binding and exact two positive journal sequences; fail-closed final receipt after clean exit/EOF, teardown and matched pre/post window identity/reset reconciliation. Never redirect or reuse consumed identities. | RETIRED (historical blocked) | N1 | E3 §§2–3, 5; historical controller intentionally rejects new success inventory | Carry forward matching ack/turn ID, strict final receipt, post-reset comparison and no-replay gaps to S3/S5; no toy identity or invocation. |
| N3 — Absolute deadline and bounded resources | One monotonic 60-second whole-process success deadline from before route launch through verified cleanup; finite startup/frame/capture budgets, no reconnect/replay/controller retry; bounded emergency containment after deadline is not success. | RETIRED (historical blocked) | N1 | E3 §4; relative wait and unbounded startup/capture gaps | Carry forward absolute deadline/resource gaps to S3; preserve E1, delta-qualify only affected path. |
| N4 — Exact runtime and containment | Pin actual source/client/helper/image/dependency/config/route/tool policy bytes and fresh identity; validate strict config, marker-only exact-argv execution gate, empty isolated read-only work, zero enabled skills/integrations, protected journal/credential FDs, denied tool egress/host/grader/history and no escalation; independent owning-reader and denial checks. | RETIRED (historical blocked) | N2, N3 | E3 §§2, 4; source closure known, installed pins unknown; E5 negatives | Exact-marker gate rejected; no toy run. Shared isolation, FD, credential, route, tool network, no-escalation and context protections remain mandatory in S3. |
| N5 — Fresh personal route/settings/headroom | Reviewed binding and current account-matched ChatGPT-only observations; refresh (<=30s) at each required execution gate, ordinary included use, explicit numeric zero spendable credits, reload off, complete windows <=15% used and reset beyond cap; explicit catalog alias/effort/default tier, reviewed alias and built-in recovery risk, no fallback; fresh matched post-observations. | RETIRED (historical blocked) | N2, N3, N4 | E3 §§2, 4; E4 candidate only | Toy ceiling/approval not transferable. Fresh study policy and headroom under S2/S5. |
| N6 — One-shot authorization | Independently reviewed exact distinct prospective binding, pins, fake-delta evidence, remaining risks, stop rules, one fresh thread/one turn and 60s cap; explicit separate owner decision. | RETIRED (historical pending) | N2, N3, N4, N5 | E3 §5 | No new authorization, reservation or replacement attempt for the marker. |
| N7 — Native local telemetry | One submission, matching RPC acknowledgment/turn ID, complete correlated marker/tool/usage/terminal telemetry, clean exit, actual EOF, final receipt, verified whole-tree/relay teardown and bound post-observations; no refusal, ambiguous replay or missing data. | RETIRED (historical unobserved) | N6 | E3 §3 | Unobserved; required local native telemetry remains study fidelity criterion under S3/S6, not a successful diagnostic. |

**Not an actionable gate:** provider admission cannot be proven from local
flush, early event, acknowledgment, marker, usage or teardown. Reject any
rerun to prove admission or retrospectively resolve either consumed attempt.
A better-classified local refusal is useful only for the distinct E3 question;
it does not qualify native success or the study.

## Active four-arm study gates

E6 — [Study-relevant qualification contract](FOUR-ARM-READINESS.md#prospective-study-relevant-qualification--owner-decision-2026-12-16): owner-approved diagnostic retirement; non-executable prospective study path, pinned-source transport review, six new synthetic counterexamples and explicit staged pre/post authorization requirements. No native fidelity observed.

E7 — [Study adapter/controller fake delta](evidence/study-adapter-offline-20261216.md): bounded fake app-server protocol, strict correlated multi-tool and cumulative usage subset, synthetic final gate/pre/post window binding, targeted Windows pipe/watchdog evidence; relay/independent whole-tree observation, new Linux delta and installed native runtime remain unverified.

E8 — [Linux study delta candidate](evidence/study-adapter-offline-20261216.md#e8--linux-study-delta-candidate-2026-12-16): test-only 26-case Linux namespace/relay/process-absence path, 16-file exact LF inventory, Windows affected pipe and mocked refusal tests passed; owner-run Linux qualification recorded in E9.

E9 — [Owner-run Linux study qualification](evidence/study-adapter-offline-20261216.md#e9--owner-run-linux-study-qualification-2026-12-16): exact E8 candidate, 16/16 hash checks, 26/26 synthetic cases (two positive, 24 refusals), 11/11 focused regressions, relay and process absence on every case, stage cleaned and designated guest stopped. Scoped fake qualification only.

E10 — [Native schema review and resource-limit delta](evidence/study-adapter-offline-20261216.md#e10--native-schema-review-and-resource-limit-delta-2026-12-16): native terminal full-inventory conflict; 18/18 Windows focused tests (26 affected synthetic cases); scoped absolute deadline and Linux hard per-file capture candidate, Linux delta UNOBSERVED.

E11 — [Owner-run Linux resource qualification](evidence/study-adapter-offline-20261216.md#e11--owner-run-linux-resource-qualification-2026-12-16): exact E10 candidate, 17/17 source hashes, 26/26 affected fake cases, 15/15 focused tests, 3/3 hard per-file capture tests; process absence, relay closure, stage cleanup and designated guest stopped. Scoped deadline/per-file capture evidence only; aggregate resources and native fidelity unqualified.

E12 — [Persisted-history candidate and aggregate resource boundary](evidence/study-adapter-offline-20261216.md#e12--persisted-history-candidate-and-aggregate-resource-boundary): owner agreed to prospective offline exploration; pinned paginated store source reviewed, isolated pure history reconciliation 5/5 tests (four positive ordering/view combinations, 30 negative subcases, existing terminal-only refusal). No live transport, startup/item schema or actual store proof. Read-only guest capability receipt pending; aggregate caps unqualified.

E13 — [Owner capability receipt and boundary blocker](evidence/study-adapter-offline-20261216.md#e13--owner-resource-capability-receipt-2026-12-17): cgroup v2 CPU/memory/PID available, none enabled for children, PID1 not systemd; tmpfs supported, enforcement untested. No parent modification or settings change. New fake history integration candidate remains unpublished pending full isolated regression; partial Windows results not a qualification.

E14 — [Owner-run Linux history integration qualification](evidence/study-adapter-offline-20261216.md#e14--owner-run-linux-history-integration-qualification-2026-12-17): 23/23 source hashes, 39/39 affected synthetic cases (5 positive, 34 expected refusals), 32/32 focused regressions, relay/process absence, stage cleaned and guest stopped. Exact four modified sources qualified only on fake history exchange; installed native and aggregate boundary still unqualified.

E15 — [Dedicated personal Linux boundary plan](evidence/study-adapter-offline-20261216.md#e15--dedicated-personal-linux-boundary-plan-2026-12-17): owner approved planning; read-only Windows capability scan found Professional edition, management CLIs not visible and 24 GiB free on C:. Prefer already available personal Linux/KVM with adequate headroom; disconnected VM, guest service-manager-owned cgroups and bounded private tmpfs candidate. No provisioning, guest or host changes, enforcement or live authorization.

E16 — [Windows storage and container alternative](evidence/study-adapter-offline-20261216.md#e16--windows-storage-and-container-alternative-2026-12-17): three alternate fixed NTFS volumes meet planning disk floor; Docker CLI present, no observed local backend, Hyper-V management unavailable in restricted surface. Docker is candidate for scoped inert resource qualification only, pending personal local engine and image/readback evidence; WSL E13 blocker remains.

E17 — [Owner Docker capability receipt](evidence/study-adapter-offline-20261216.md#e17--owner-docker-capability-receipt-2026-12-17): personal local Linux engine reports cgroup v2/cgroupfs, 8 CPUs, ~11.68 GiB backend RAM; Windows available RAM 5.86 GiB, below E15 new-VM planning floor. No standard candidate image appeared in the local filtered list. Agent API access denied; no container enforcement or image pin. Separate image acquisition decision required; no pull or settings change.

E18 — [Pinned image acquisition and resource candidate](evidence/study-adapter-offline-20261216.md#e18--pinned-image-acquisition-and-resource-candidate-2026-12-17): owner approved one official Python image; exact linux/amd64 manifest digest and local image receipt match, 176143134 bytes. Initial PowerShell reference construction defect reproduced and corrected before successful pull. Six-case inert resource wrapper prepared and syntax-checked only; actual container enforcement and full isolation unobserved.

E19 — [Owner Docker aggregate resource receipt](evidence/study-adapter-offline-20261216.md#e19--owner-docker-aggregate-resource-receipt-2026-12-17): exact E18 wrapper/image, 4/6 cases pass (under, CPU throttle +15, memory OOM kill +1, PID max event +1 / seven reaped), all six containers absent per daemon. Both tmpfs cases refused with exit mismatch before receipt; no storage pass. Targeted same-flags diagnostic candidate only; no repeats of four passing cases.

E20 — [Tmpfs diagnostic and boundary decision](evidence/study-adapter-offline-20261216.md#e20--tmpfs-diagnostic-and-boundary-decision-2026-12-17): initial RAM precheck refuses correctly; later at 10.42 GiB/12% CPU, same-flags tmpfs startup fails (created, PID zero, state exit 128, CLI exit 1, no receipt, container removed). Pinned Moby source rejects noswap and predicts exact observed error lengths; installed-engine error not directly captured, started flag unreliable due PowerShell date conversion. Reject current Docker route for complete boundary, retain E19 scoped passes and pursue existing dedicated VM/physical host only.

E21 — [Owner Windows virtualization inventory](evidence/study-adapter-offline-20261216.md#e21--owner-windows-virtualization-inventory-2026-12-17): normal owner PowerShell returned no Get-VM/New-VM/Get-VMHost or vmms service rows. No affirmative Hyper-V management availability; no enablement/install. Prefer existing personal Linux desktop read-only E15 inventory next.

E22 — [Personal-only boundary and hosted alternatives](evidence/study-adapter-offline-20261216.md#e22--personal-only-boundary-and-hosted-alternatives-2026-12-17): owner Linux desktop is work-only, ruled out; no company infrastructure. Codespaces standard VM has outbound internet and repository token; not disconnected or credential-free. Coder provisions an underlying VM/container, not itself resource or isolation enforcement; work Coder prohibited, no personal deployment assumed. Prefer reviewing existing personal Windows Hyper-V feature status before any separate enablement/provision decision.

E23 — [Reusable personal workspace architecture candidate](evidence/study-adapter-offline-20261216.md#e23--reusable-personal-workspace-architecture-candidate-2026-12-17): anticipated recurring studies justify reviewing one reusable Coder VM-backed template. Direct guest or Coder + independent microVM is prospective only; Firecracker requires KVM and a qualified host, cloud nested virtualization availability unverified. No company materials, personal cloud resources, credentials, costs or agents used. Keep harness backend-neutral, privilege separated and live hold.

E24 — [Personal workspace vertical-slice acceptance contract](evidence/study-adapter-offline-20261216.md#e24--personal-workspace-vertical-slice-acceptance-contract-2026-12-17): one disposable guest, pinned artifacts, inert boot, external whole-domain crash cleanup and duplicate-launch refusal; then independent aggregate resource/storage proof before optional Coder dispatch qualification. No external deployment receipt is transferable; no employer material or implementation imported. Personal host/provider selection and cost/provisioning authorization still pending.

E25 — [Personal GCE cost and provisioning plan](evidence/study-adapter-offline-20261216.md#e25--personal-gce-cost-and-provisioning-plan-2026-12-17): N2 standard-2/4 eligible candidate, E2 not nested-capable; public illustrative USD $0.097118/$0.194236 per hour, 50 GiB balanced disk ~$5/month. Proposed N2 standard-4 one four-hour disposable host, ~$0.82 compute/disk/IP estimate before extras, $5 planning allowance not a guaranteed cap/approval. No always-on Coder or cloud account access; exact eligibility, pricing, pins, budget and provisioning approval pending.

E26 — [Direct E2 VM alternative to nested Firecracker](evidence/study-adapter-offline-20261216.md#e26--direct-e2-vm-alternative-to-nested-firecracker-2026-12-17): owner favors simpler infrastructure; E2-standard-2 dedicated fresh Linux VM with systemd cgroups and private worker network/mount/identity is preferred candidate if equivalent isolation independently proven. $0.06701142/hour, ~$0.32 four-hour disposable baseline. Cloud metadata bypasses VPC firewall; no attached service account, private worker loopback and metadata denial required, no claim of no-NIC whole VM. Retain N2/Firecracker fallback if review fails.

E27 — [Provider-neutral alternatives and Coder scope](evidence/study-adapter-offline-20261216.md#e27--provider-neutral-compute-alternatives-and-coder-scope-2026-12-17): direct VM experiment has no Coder dependency; optional lifecycle automation later only if justified. Public price comparison GCE E2, Lightsail, DigitalOcean, Vultr, Hetzner, OCI ARM and managed sandboxes; no alternative presently qualifies exact boundary. E2 remains preferred for existing price model and native VM expiry, direct-VM alternatives possible; no account access or deployment.

E28 — [Personal headless host and future expansion](evidence/study-adapter-offline-20261216.md#e28--personal-headless-host-and-future-expansion-2026-12-17): dedicated personal x86 Linux host with KVM/no-NIC test VMs could avoid cloud management and metadata complications. Mini PC viable for EGCA; owner interested in future local inference, so GPU-expandable tower and 32–64 GiB RAM worth comparing. No purchase, inference, host setup or changed study treatment authorized; hardware availability and qualification pending.

E29 — [Existing personal host and independent review-material check](evidence/study-adapter-offline-20261216.md#e29--personal-existing-host-and-independent-review-material-check-2026-12-18): [MacBook inventory decision](evidence/study-adapter-offline-20261216.md#e29-macbook-inventory-decision-2026-12-18) rejects this configuration. Owner macOS inventory confirms 8 GiB installed, insufficient for E15's 8 GiB available before allocation. Battery service recommended, SSD health unknown. Static S4 review: both canonical reviewer excerpts exactly match pinned-source derivations, existing packet/archive code and refusal tests reused; public #9 milestone says no treatment output, private absence and independent human review remain unverified. No native or other execution.

E30 — [Dedicated-host capacity experiment deferred; cloud-first](evidence/study-adapter-offline-20261216.md#e30--dedicated-host-capacity-experiment-deferred-cloud-first-2026-12-18): owner approved logging a future empirical host-reserve qualification, not lowering E15 or provisioning. E29 rejection stands under current criteria. Separate reviewed, inert staged measurement with pressure/OOM/swap/management/teardown checks needed before any host-specific reserve amendment. Immediate work returns to cloud candidate review; recommend E25 N2-standard-4 with ordinary KVM/no-NIC guest to retain E15/E24; E26 E2 remains conditional on independently demonstrated equivalent worker boundary. Public prices and expiry controls rechecked; no account or resource access.

E31 — [Personal GCE preprovision contract](evidence/study-adapter-offline-20261216.md#e31--personal-gce-preprovision-contract-2026-12-18): owner accepted N2 direction; personal account but no project. Candidate South Carolina N2-standard-4, 64 GiB disk, no-NIC L2, four-hour absolute expiry/delete, ~$0.83 reference baseline before extras, $5 planning allowance only. Exact personal project, quote, quota, images, package/source pins, access and separate provisioning approval blocked. No cloud changes or execution.

E32 — [Personal cloud project and compute preflight](evidence/study-adapter-offline-20261216.md#e32--personal-cloud-project-and-compute-preflight-2026-12-18): owner created personal project with linked free trial and enabled Compute Engine (verified). Project-only ancestry displayed, personal Owner/default compute account in visible IAM. N2 regional quota 200/0 used, SSD 250 GB/0 used; draft N2-standard-4 available in us-east1-b, exact Ubuntu image name, 64 GB balanced disk and date/Delete form controls observed; ~$0.83 undiscounted four-hour baseline. Unsafe console defaults rejected, draft discarded. IAP/API/access, image ID, global/IP quota, nested trial eligibility, exact guest/source/package pins and separate provision approval remain. No launch; previous lease refusal reconciled atop Farooq audit.

E33 — [Owner CLI cloud preflight](evidence/study-adapter-offline-20261216.md#e33--owner-cli-cloud-preflight-2026-12-18): owner-reported read-only responses confirm active project with no parent returned, N2-standard-4 4 vCPU/16 GiB, exact READY x86-64 Ubuntu host image ID, and sufficient displayed regional/global/IP quota for one candidate. IAP enabled-service query blank; owner-only enablement/readback next. Actual trial admission, package/guest/source pins, exact approval and resource/isolation qualification remain blocked.

E34 — [IAP and guest-image reference pin](evidence/study-adapter-offline-20261216.md#e34--iap-and-guest-image-reference-pin-2026-12-18): owner confirms IAP enabled/verified (not a tunnel test); official Ubuntu 24.04.5 amd64 server ISO expected SHA-256 and CD-signing fingerprint recorded, signature/bytes not yet verified. Effective nested policy, inherited metadata and empty dedicated resource scope read-only checks next; exact approval, package/source/runtime and teardown qualification remain pending.

E35 — [Owner policy/metadata preflight](evidence/study-adapter-offline-20261216.md#e35--owner-policy-and-metadata-preflight-2026-12-18): owner-relayed Codex CLI receipt, project metadata query succeeded with no keys; both nested effective policy queries blocked by disabled Organization Policy API. Owner-only decision to enable API for readback, not alter policy. Managed shell credential-store access denied; existing personal owner-run route works. No VM or live action.

E36 — [Effective policy and signed guest manifest](evidence/study-adapter-offline-20261216.md#e36--effective-nested-policy-and-signed-guest-manifest-2026-12-18): both effective disable constraints explicitly unenforced; pinned host image, IAP service and signed guest checksum manifest verified. ISO bytes, actual IAP/KVM, isolation and teardown remain untested. Exact owner provisioning decision pending.

E37 — [Approved L1 and offline acquisition](evidence/study-adapter-offline-20261216.md#e37--approved-l1-preflight-and-offline-acquisition-2026-12-18): admitted once; strict IAP SSH, installed host provenance, KVM API 12, headroom and downloaded guest ISO verified. Acquisition IPv4 removed. L2 lifecycle, limits and cloud deletion pending.

E38 — [Disconnected guest and abnormal teardown](evidence/study-adapter-offline-20261216.md#e38--disconnected-installed-guest-and-abnormal-teardown-2026-12-18): installed guest boot/isolation, active KVM, E15 host headroom, supervisor SIGKILL, exact guest/cgroup/socket teardown and duplicate refusal qualified. Two earlier boot negatives retained. Aggregate limits and cloud deletion pending.

E39 — [Aggregate limits and verified cleanup](evidence/study-adapter-offline-20261216.md#e39--aggregate-limits-and-complete-temporary-cleanup-2026-12-18): exact E15/E24 offline infrastructure slice qualified. Six positive/negative limit cases, `noswap` tmpfs and independent guest and cloud cleanup passed. S3 authenticated runtime, context and grading remain blocked; live HOLD.

E40 — [Offline four-arm context readback](evidence/study-adapter-offline-20261216.md#e40--offline-four-arm-context-readback-2026-12-18): four fresh static contexts, identical neutral task/baseline, exact A–D suffixes and original D package only in D. Three contamination controls refused. Native effective context and authenticated worker/grader remain blocked.

E41 — [Owner adopts private disposable paginated history](evidence/study-adapter-offline-20261216.md#e41--owner-adopts-private-disposable-paginated-history-2026-12-19): one fresh store/thread/turn per arm and one bounded full-history reconciliation through E12/E14. Prospective design only. No provisioning, launch, model access or execution authority.

E42 — [Pinned native schema translation review](evidence/study-adapter-offline-20261216.md#e42--pinned-native-schema-translation-review-2026-12-19): one-read request aligns with the pin; direct native frames need explicit translation for startup, turn/item/usage metadata and complete inventory. Source comparisons and seven targeted refusal witnesses passed. Zero-tool handling, strict translation and runtime gates remain open.

| Gate | Acceptance criterion | Status | Depends on | Evidence | Next action |
| --- | --- | --- | --- | --- | --- |
| S1 — Governing inputs | Preserve preregistration, historical proposal/checksum, original D and treatment/fixture provenance; original D applies, no unapproved substitution; smoke excluded from confirmation. | QUALIFIED (historical provenance only) | — | E4 immutable pins | Rehashed governing protocol and proposed smoke exactly; public study/Ponytail refs unchanged. Verify future staged bytes under S3/S6. |
| S2 — Common settings | Explicit same model/effort/speed and supported sampling across A–D; prospective alias/drift/window and bounded native recovery policy accepted, no controller retry or fallback. | BLOCKED | — | E4 candidate policy | E6: candidate gpt-6-astra/medium/default, common 60-minute block, no fallback/controller replay; separate informed alias/recovery acceptance and fresh catalog plus runtime readback required. No snapshot invented. |
| S3 — Study runtime, context and grading | Pre-turn independently qualified common authenticated workspace-write/tool-network-isolated runtime, exact protocol adapter and context staging; live native fidelity remains an outcome under S6, unobserved before any new authorization. Fresh per-arm contexts, D-only exact governing skill, no cross-run leakage. Calibrated baseline/references/anti-reference and neutral tasks under pinned dependencies; inventoried final product only into separately isolated grader; generated code treated as untrusted. | BLOCKED | S1, S2 | E4, E1, E6, E7, E8, E9, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20, E21, E22, E23, E24, E25, E26, E27, E28, E29, E30, E31, E32, E33, E34, E35, E36, E37, E38, E39, E40, E41, E42 | E10: native terminal summary/notLoaded conflicts with independent full inventory; ephemeral history reads refused. E12: ADAPT candidate to private fresh non-ephemeral paginated store; pure full single-turn reconciliation seam tested; no legacy/summary fallback, no native adapter or isolation proof. E11 qualifies changed supervisor deadline/per-file capture in isolated fake Linux path. E13: current guest root has no enabled child controllers and no systemd PID1. Aggregate CPU/memory/PID BLOCKED without a separately reviewed delegated boundary; tmpfs availability only. E15 owner-approved dedicated VM plan; E16 sufficient alternate Windows disk space, Docker candidate for scoped inert resource tests; E17 confirms owner personal engine/cgroup v2 metadata only; local candidate image absent from filtered inventory and agent API denied; E18 exact official image acquired; E19 owner-run scoped aggregate CPU/memory/PID pass at exact inert Docker boundary only, tmpfs exit mismatch and full runtime/grader/host-wide isolation still blocked. E20 same-flags diagnostic refuses; upstream source/byte-length match strongly implicates noswap validation, exact installed error unobserved. Reject current Docker route for complete isolation; preserve E19 scoped evidence, E21 owner Windows inventory returned no Hyper-V management/service rows; E22 Linux desktop is work-only and excluded. Codespaces/Coder do not independently meet disconnected/credential-free boundary. E23 expected recurring study use justifies prospective reusable Coder template review, with separate provisioner/worker/grader, direct VM versus microVM evidence; E24 minimal one-guest lifecycle/crash/no-replay and resource delta contract defined; E25 public GCE N2 cost model; E26 direct E2-standard-2 candidate simpler and cheaper, systemd cgroup/tmpfs and private worker namespace + independent grader/identity require prospective equivalence review before changing no-NIC guest design. E27 Coder is explicitly optional, compare provider-neutral direct VM and only if needed managed sandbox alternatives; E28 personal headless x86 KVM host is alternative; future local inference favors expandable tower only if owner values broader use. E29 [MacBook inventory decision](evidence/study-adapter-offline-20261216.md#e29-macbook-inventory-decision-2026-12-18) excludes this 8 GiB host. Stop before installation. E30 defers separately reviewed dedicated-host reserve experiment; E15/E24 remain in force. Owner prioritizes cloud now: recommend reviewing E25 N2-standard-4 with disconnected KVM guest before any acquisition; E26 direct E2 only if equivalent worker boundary is independently qualified. Surface and hardware purchase deferred. E31 proposes exact boundary and lifecycle; E32 verifies owner project, linked free trial, Compute Engine API, partial quota, N2 form availability/cost, candidate host image name and expiry/delete controls. Reject unsafe console defaults; no VM created. E33 owner CLI receipt verifies displayed global/IP quota and exact host image ID; E34 owner confirms IAP enabled and verified; reference guest ISO checksum/signing fingerprint pinned; E35 owner reports no project-wide metadata keys at observation; both effective nested policy queries blocked by disabled Organization Policy API. E36 verifies both effective disable constraints are unenforced, the exact host image, enabled IAP service and signed Canonical checksum manifest. E37 verifies actual GCE admission, host KVM API, IAP path, installed host inventory and acquired ISO. E38 qualifies the installed no-NIC guest and independent abnormal teardown. E39 qualifies aggregate CPU/memory/PIDs, tmpfs byte/inode exhaustion with noswap, and complete guest/cloud cleanup. This closes the E15/E24 offline slice. E40 checks exact local context staging bytes; effective native context, authenticated runtime and the isolated grader remain unqualified. Local Hyper-V feature state remains possible read-only path; separate approval before enablement/reboot/provisioning. Do not rerun Docker or lower no-swap/storage contract. E14 qualifies the exact synthetic history delta. E41 adopts that prospective design; E42 reviews the pin and records the remaining strict schema translation and zero-tool classification work. Remaining S3 work includes that implementation, actual worker/store/context/grader isolation, runtime identity and resource configuration, and independent cleanup. Native turn fidelity belongs to the existing proposed S6 smoke under separate authorization. |
| S4 — Scientific neutrality and review | Two independent blinded trained human reviewers, frozen six dimensions/anchors, separate raw ratings and guesses; prior-output absence, cross-study identity and neutrality confirmed; retain uncertainty and applicable S5 suppression. | BLOCKED | S1 | E4, E29; readiness/preregistration | E6: reuse [neutrality correction](evidence/neutrality-correction.md), existing rubric and packet builder. Public #9 milestone reports no prior output; private absence and cross-study identity unverified. No reuse assumed. E29 exact static rubric/envelope excerpt check 2/2; existing mechanical packet evidence not human blinding. Two available independent human reviewers, training and neutral classification still required; no recruitment. |
| S5 — Fresh study capacity | Account-matched observation-based zero credit/reload-off and sufficient declared included headroom for the exact study block, fresh bound pre/post evidence and stop policy; explicit residual billing uncertainty. | BLOCKED | S2, S3 | E4, E6, E7; no fresh study headroom | E7 synthetic gate rejects stale/insufficient/changed windows, reset inside block, late success and mismatched post receipts. Still require owner-approved thresholds and fresh authoritative matched facts at separately authorized window. No percentage-to-token conversion, toy ceiling or purchase. |
| S6 — Manifest and smoke decision | Exact independently reviewed new manifest for four serial instrumentation-only runs (max 600s per arm, zero automatic retries), same settings/context, frozen provenance, risk/cost/window/stop rules and separate informed staged authorization after pre-turn prerequisites. Actual native study fidelity must be verified on the first planned arm and each subsequent planned arm before continuation/qualified smoke; failure stops, no replay. | PENDING (HOLD) | S1, S2, S3, S4, S5 | E4 | E6: review prospective pre-turn vs observed fidelity gate split; historical synthetic preflight and launch guard remain unchanged. No dispatchable manifest, smoke or approval now. Verify first and each later planned arm only under distinct future approval; stop on any failed receipt. |
| S7 — Pilot/confirmation decision | Qualified smoke fidelity, separately frozen pilot (at least eight tasks), prospective power/analysis and independent approval; preserve C–D primary comparison, margins, veto, clustering and multiplicity. | PENDING (HOLD) | S6 | Preregistration; E4 | No pilot or confirmation authorization; smoke is not an effectiveness result. |

### Research plan follow-up from the Farooq audit (2026-12-18)

[Audit and decisions](farooq-validity-audit.md#research-plan-update) at E31.
S4/S6 document fixture exposure, grader counterexamples and package identity.
S7 assess hard-outcome and joint decision precision in the existing pilot
simulation and scope conclusions to the frozen D revision. Preserve the
preregistration, existing gate states and execution HOLD.

[Four-paper follow-up and R-005 reproduction](four-paper-review.md) at E32.
S4/S7 check allowed state changes by readback as well as denied effects.
A response-only variant passed 6/6 original tests. Readback rejected it
and retained both references. R-005 stays calibration-only. No gate advanced.

## Invariants and update rule

- Preregistration revision `3c14bd949e84116b1792d8ad08a15701fe0da1c6`;
  governing D `20718957c333dcde9ddf0dbdb0dd36d7c73c9072`;
  frozen proposed-smoke SHA-256
  `e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba`.
  See E4 for fingerprints and byte conventions, not a new freeze.
- Both attempts `dcc48b028ad36df61b069929184fae9c7bdd6fbe` and
  `42f6bd428b45e202b7c58e017340a52c6ccea6ff` remain permanently consumed.
  Preserve historical launch guards. This tracker cannot change execution
  authorization, create reservations, access accounts/providers, or initiate
  native work, smoke or pilot.
- Before editing, check research head and active issue ownership. Update a row
  only against an observable acceptance criterion and a durable evidence link
  (exact tested SHA/digest, relevant commands/results and scope; time and
  freshness window for expiring observations). Keep negative/unknown findings
  and evidence history in the existing notes/issue, never raw private receipts.
- When a material assumption or relevant code/pin changes, mark affected rows
  BLOCKED, cite which evidence was invalidated and qualify only the necessary
  delta. No repeated passing tests for unrelated documentation edits. Do not
  auto-promote dependents or turn partial observations into proof.
- Record Adopt/Adapt/Reject/Repeat decisions only for meaningful unresolved
  capability choices; ordinary work needs no artificial experiment. Reuse the
  existing artifacts; no secondary board, dashboard, automated trigger or
  duplicated receipt ledger. Keep #21 as coordination and decisions, link this
  file rather than duplicating its table.

**Next decision (HOLD):** Marker-only diagnostic retired by owner decision;
N1 remains scoped qualified, N2–N7 retired without passing them. Active study
contract E6 preserves all shared safeguards and native-fidelity obligation.
E7 completes the narrow fake pipe delta and synthetic controller observation
checks; S3/S5 remain BLOCKED. E9 qualifies the exact E8 Linux fake delta with
relay and independent process absence. E10 source review found native terminal inventory conflict; preserve refusal.
E11 qualifies changed supervisor deadline/per-file capture on exact E10 source;
no repeat without a material delta. E41 adopts the E12/E14 private disposable
paginated history design for S3. Source-pinned native schemas, actual worker,
store, context and grader isolation, runtime identity and resource configuration,
and independent cleanup remain. No live approval or final settings freeze. E13 read-only guest capability receipt identifies a real delegation blocker;
no parent/root mutation allowed. E14 qualifies the isolated synthetic history delta; no repeat absent material
change. Next qualify source-pinned native schema translation offline and
obtain a separately reviewed predelegated personal boundary before actual
aggregate resource qualification. E15 plans a disconnected personal Linux VM;
E16 confirms alternate Windows storage headroom and identifies Docker as a
candidate for narrow offline resource qualification. E17 owner confirmed personal-only local engine and cgroup v2 capability metadata;
no standard candidate image found, host RAM below new-VM floor and agent API
permission denied. E18 owner-approved minimal official image acquired by exact
platform digest; E19 owner-run 4/6 cases qualify scoped aggregate CPU/memory/PID
with daemon-reported removal; two tmpfs cases refuse before a receipt. Targeted
same-flags diagnostic E20 refused; preserve four passing cases. Reject Docker
as complete boundary for now; owner read-only inventory for existing personal
Hyper-V/equivalent or dedicated Linux/KVM next, no provisioning authorized.
E21 owner normal Windows terminal returned no Hyper-V cmdlets or service.
E22 owner ruled out Linux desktop as work-only. Review personal Windows
Hyper-V optional-feature state read-only; separate approval required before
any enablement or reboot. E23 prospective reusable Coder/VM architecture
is worth evaluating for repeated studies, not a qualification or deployment.
E24 defines the one-guest vertical slice and independent receipt/cleanup
criteria before optional orchestration qualification. Personal host selection
and exact approved provisioning remain pending. E25 prospective four-hour
personal GCE N2 candidate (~$0.82 baseline, $5 planning allowance) with cloud
expiry/delete and no always-on services; owner cost/plan decision before
any account access or provisioning. E26 direct E2 candidate preferred
for separate review of equivalent worker isolation; no waiver of E15/E24
or production guards. N2 remains fallback. E27 confirms Coder is not an
experiment gate; choose simplest qualified personal VM and defer automation.
E28 personal headless hardware candidate may eliminate cloud metadata and
billing dependencies; no purchase or inference authorization. E29 [inventory](evidence/study-adapter-offline-20261216.md#e29-macbook-inventory-decision-2026-12-18)
excludes the dedicated MacBook as an E15 VM host. E30 records a future
bounded capacity experiment, does not amend E15, and defers home hardware.
E31 records N2-standard-4 KVM/no-NIC candidate, priced lifecycle and unverified pins. E32 verifies personal project/Compute API, partial quota and draft price/availability; E33 verifies displayed quota and host image identity; E34 owner confirms IAP enabled; official guest ISO reference checksum and signing fingerprint recorded. E35 metadata keys absent at observation; nested policy blocked by disabled API. E36 resolves the API/policy readback and verifies the signed guest manifest. E37–E39 complete owner-approved offline N2/L2 qualification and verified deletion; E26 remains a separate candidate. Static S4 excerpt recheck 2/2; no
human review/prior-output proof, no rerun of qualified mechanics.
No Codespaces creation,
cloud resources or Coder deployment. No existing Docker/WSL settings or
other workloads changed; separate VM remains stronger boundary. No
historical guard or frozen manifest change. S2/S5 require separate informed
settings/alias/recovery and actual capacity evidence at a separately authorized
window. S4 requires independent human reviewer availability, training and
prior-output absence confirmation. No live authorization, smoke, pilot or
provider admission claim follows. Reuse qualified evidence; no more marker work.
