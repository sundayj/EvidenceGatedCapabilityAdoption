# Candidate decision: common settings and distinct telemetry evidence

Status: **prospective, non-executable, not approved for dispatch**. Prepared from
research tip e33cffe9e9e920957ba95bf8223352f3c3ed0113. This records candidates and
pending decisions only; no guard, treatment, account setting or consumed artifact
changes. Governing preregistration remains 3c14bd949e84116b1792d8ad08a15701fe0da1c6,
particularly sections 4, 5, 9, 10 and 18. The historical proposal/checksum remain
unchanged. See [four-arm readiness](FOUR-ARM-READINESS.md) for costs and other gates.

## Candidate common contract for all four arms

| Field | Prospective selection | Evidence and pending qualification |
| --- | --- | --- |
| Model | Explicit gpt-6-astra; immutable snapshot null | Historical authenticated catalog observed this alias. No immutable candidate is evidenced; fresh catalog availability and acceptance of alias risk required |
| Effort | Explicit medium in every turn | Historical catalog advertised low/medium/high/xhigh/max/ultra; medium is supported by that receipt, not newly observed now |
| Speed | Explicit serviceTierForTurn="default" for every new turn | Tagged schema says standard speed; omission inherits thread tier, so do not omit. No priority/Fast or silent substitution |
| Client | Codex 0.154.0 Linux x64, binary SHA-256 3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022 | Historical pin; rehash actual future binary/helpers. Release source tag is not installed-binary attestation |
| Runtime/tools | One frozen OS/dependency image, common native shell/edit/test tools, workspace-write with tool network denied, never approvals/user reviewer, no external integrations or cross-run state | Exact image/config/tool inventory digests remain null/blocking. The read-only toy profile cannot simply be reused for coding. Freeze and qualify the same supported profile for A-D before execution |
| Treatment exposure | A-C no treatment skills; D only original governing package | Preserve D commit 20718957c333dcde9ddf0dbdb0dd36d7c73c9072 and exact staged bytes; do not disable D's assigned skill or add it to A-C. Identical common instructions otherwise |
| Sampling | Unsupported or unavailable controls recorded as such, never invented values | Freeze every actually configurable value; any unknown materially relevant behavior stays explicit |
| Controller retry | Zero automatic replay, resubmit or retry; ambiguous write consumes attempt | Preserve original smoke policy. Preregistration section 18's permitted predeclared infrastructure exceptions do not grant automatic retries here |
| Native transport recovery | Candidate: normal pinned built-in connection recovery, within the same 600-second run cap | Requires a prospective study decision; prior approval was toy-only. Zero-retry overrides of built-in openai provider failed strict config historically. Do not substitute provider or claim retries disabled |
| Window | Candidate: all four serial runs finish within 60 minutes of one approved catalog/settings freeze | Check identity/settings/catalog before each run. No observation refreshed silently to extend block. This bounds drift exposure, not provider weights |

Decision required: accept this alias/effort/standard-speed and bounded native
recovery policy prospectively, or hold. If an immutable ID later becomes available,
it is a separately reviewed new candidate, never an automatic alias replacement.
Withdrawal, changed catalog/settings/runtime, unsupported effort/tier, expiry or
fallback stops the block; retain incomplete outcomes and deviations. Do not pool
materially changed configurations; new settings require a separate frozen replication.
No time window or trial date is activated by this proposal.

Reproduce evidence without starting a client: read the historical catalog/settings
receipt in [TOY-CONTROLLER-REVIEW](TOY-CONTROLLER-REVIEW.md#exact-toy-settings-proposed-for-review),
then compare official rust-v0.154.0
[TurnStartParams](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server-protocol/schema/json/v2/TurnStartParams.json),
blob 2ba2e1f4830ad3639715e678e70df9640b7ff405: model, effort,
serviceTierForTurn and its standard-speed description. A schema documents shape;
it does not establish present account availability. Fresh no-turn metadata, if
separately performed, must be sanitized, bound and timestamped before a run decision.

## Is a distinct one-time diagnostic useful?

**Conditionally yes for local protocol/telemetry discrimination; no for guaranteed
provider-admission proof or retrospective diagnosis. Do not rerun now.**

Original dcc48b0 attempt: coordinator reported exit 2, consumed_no_retry, no outcome,
no timeout and no phase journal; furthest stage is unknown. Instrumented 42f6bd4:
thread acknowledged, turn_write_intent and turn_flushed, then write_ambiguous with
no recorded turn acknowledgment. Both remained zero-credit/reload-off in reported
post-observations; neither proves no inference. These are sanitized historical
reports, not a new inspection of raw artifacts. See
[consumed outcome](TOY-INSTRUMENTED-OUTCOME.md) and
[controller review](TOY-CONTROLLER-REVIEW.md).

Exact 42f6bd4 toy_dispatch._protocol sends one turn/start, flushes the local pipe,
then receives ID 2 allowing item/started and turn/started before extracting turn.id
and journaling acknowledgment. Thus early turn/started alone is not an identified
old-parser defect. EOF, RPC error, unexpected envelope/notification, invalid shape
and journal failure can produce the same old durable boundary. No concrete causal
mismatch was found. The released
[turn processor](https://github.com/openai/codex/blob/rust-v0.154.0/codex-rs/app-server/src/request_processors/turn_processor.rs#L638)
(blob aec4870d8464100c74b20e9688a6818d078e93f0, lines 638-698) awaits
start_or_steer_turn before returning TurnStartResponse. Therefore lack of a reply
cannot establish that submission never happened. Schemas do not promise wire order.

| Future observation | What it would distinguish | What remains unknown |
| --- | --- | --- |
| Durable write intent / local flush | No-send boundary versus attempted/ambiguous local write | App-server receipt, acceptance, provider admission |
| Matching RPC response and server-assigned turn ID on a fresh acknowledged thread | Local protocol acknowledgment, correlated to this request | Acceptance by all hooks, provider admission or inference |
| Typed turn/started before reply | Candidate observed on this thread; bind only after matching reply | With no reply, not request-bound evidence; start is not provider admission |
| Explicit RPC error, EOF, malformed/foreign frame or journal failure category | Separates failure classes collapsed by the consumed controller | Exact remote cause; errors after submission do not imply no work occurred |
| Correlated terminal + usage + exact native marker/tool/final result | Successful or failed terminal telemetry and task-specific fidelity, if complete | Independent provider-admission timestamp, immutable model weights, study validity |
| Independent OS cleanup receipt | Client/relay/process termination | Model execution or completion at the service |

The distinct observation is bounded, durable, allowlisted classification and
request-bound lifecycle metadata before terminal validation, not a second attempt
with unchanged diagnostics. Existing PendingRecorder and fake Windows/Linux
supervision tests support this design only offline. They are NOT integrated into
a newly qualified native dispatcher. Unsupported frames must still refuse; no
arbitrary method/content logging or speculative allowlist broadening. An independent
hook is not a shortcut: [hook review](HOOK-OBSERVATION-REVIEW.md) found no qualified
private channel and hook execution means local prompt observed, not provider admission.

## Proposed prerequisite and stop contract, not an activation

1. Independently review a future exact controller integration that durably separates
   write intent, flush, matching reply, early candidate, terminal outcome and the
   existing sanitized refusal categories. Test journal failure, conflicting IDs,
   duplicate/out-of-order frames, EOF before/after ack and a real hang through the
   exact future boundary. Keep journals private from the native client; no raw
   prompts, IDs, tool/model text, paths or auth values in public diagnostics.
2. Freeze a distinct, unused one-shot identity and exact source/runtime/config/prompt
   digests only after review; do not create a reservation now or reuse either consumed
   attempt. Require an explicit new authorization for exactly one unrelated marker
   task, 60-second whole-tree deadline, no controller retries/replay/continuation.
   Propose the previously reviewed toy alias/medium/default settings and bounded
   built-in recovery for review; do not assume earlier consumed approval transfers.
3. Requalify the actual protected client route, denied tool network/credential/host/
   grader/history access, empty study context and skills, integration inventory,
   no escalation, and timeout/relay cleanup. The inert Linux relay is not this proof.
   Preserve the exact constant marker task and previously agreed toy combined-output
   criterion: one printf TELEMETRY_OK command, exit 0, exact combined marker, final
   DONE, complete native usage. Separate stdout/stderr and independent model-output
   stream proof stay unknown; no generated-code or arbitrary-tool permission added.
4. Immediately before dispatch, require matched personal ChatGPT-only account,
   finite explicit zero spendable credits, reload off, applicable included windows
   and reset evidence, all bound and no older than 30 seconds. Candidate toy ceiling
   remains at most 15% used in each declared window, reset beyond the 60-second cap,
   subject to fresh independent review. This is not capacity in tokens or a spend
   guarantee. Unknown/stale/changed/positive billing facts stop; no API fallback,
   purchase or account changes. Obtain matched post-observations and stop on drift.
5. Refuse on any prerequisite gap. After any ambiguous send consume permanently;
   no replay to recover evidence. Wrong command, extra tool, truncation, missing or
   inconsistent usage, foreign/duplicate lifecycle, protocol/journal error, timeout,
   drift or cleanup failure ends qualification. Terminal failed/interrupted is not
   success. Preserve only authorized restricted receipts and sanitized conclusions.

Decision: prepare the offline integration for independent review only if the
coordinator wants these additional local distinctions. A new attempt could yield
a better-classified refusal or complete telemetry; it cannot promise to explain
the historical failures. If the required question is specifically provider
admission timing, **recommend no rerun** until an authoritative supported observation
for that milestone is identified. Nothing reviewed here supplies it. Even a fully
successful toy check would not clear study model policy, fresh four-run headroom,
independent human review, final manifest or informed smoke authorization.

Verification for this documentation-only candidate: exact 42f6bd4 protocol path
re-read with git show; governing raw protocol digest and immutable proposal/checksum
verified. Official release-tag schema/source blobs above re-read. Pending lifecycle
3/3, acknowledgment diagnostics 2/2 and preflight 10/10 tests passed. Normal
runner.py run on the historical proposal returned real_launch_disabled and
runnable=false; git diff --check passed. No guest, client, login, account metadata
request, raw capture inspection, settings change, reservation or model request.

## Subsequent decision — 2026-12-16

Owner retired the proposed unrelated exact-marker diagnostic. The preceding
candidate remains historical, not permission to execute. The revised offline
[study-relevant qualification](FOUR-ARM-READINESS.md#prospective-study-relevant-qualification--owner-decision-2026-12-16)
retains native telemetry and shared safeguards. Common settings remain an
unapproved candidate requiring separate informed acceptance and fresh evidence.
