# Authenticated preflight and one-attempt controller review

2026-12-14. Starting head `94d9f77a36af3661dd7987ef8b991888c0c21e6d`.
**Blocked, non-executable controller specification for independent review.** No
thread/model turn was started. The existing study runner remains hard-disabled.
This is only the separately approved unrelated resource-bounded toy probe.

## Sanitized authenticated receipt

Observed at `2026-12-14T18:14:23.803117+00:00` through the exact dedicated worker's
protected route, using account/read, account/rateLimits/read, model/list,
config/read, integration lists and standalone command/exec. Identifiers and
credential values were neither printed nor retained in the public receipt.

| Requirement | Actual evidence |
| --- | --- |
| ChatGPT auth / personal subscription | true / true |
| Expected owner's account match | **unknown**: no independently verified identity reference available to compare |
| Explicit zero spendable credits | true: finite numeric balance zero, hasCredits=false, unlimited=false |
| Auto-reload off | **unknown**: inspected rate-limit schema exposes no auto-reload field |
| Ordinary included usage allowed | true from authenticated backend metadata |
| Included headroom | primary percentage window present, remaining percentage positive, reset in future; sufficiency threshold not yet prospectively fixed |
| Effective policy | approval_policy=never; approvals_reviewer=user; named read-only/network-denied profile; web search disabled |
| Optional feature denials | apps, auth_elicitation, browser_use, computer_use, image_generation, memories, multi_agent, remote_plugin, tool_suggest all read back false |
| Integration inventory | MCP/app lists empty and complete; local plugin marketplaces empty, no errors |
| Skill discovery | zero enabled skills |
| Actual credential storage | present/readable to trusted controller; native tool readability denied without reading its contents |
| Native resource check | marker succeeded; protected credential/canary/grader/prior-run/relay reads and workspace write denied; host Windows mount absent |
| Controller egress / tool separation | two allowed HTTPS controls 200/200/0; six disallowed proxy controls 403; direct provider IP denied |

No inference is made from account login success about owner identity, reload state,
or sufficient allowance. The expected-owner comparison needs a trusted owner-confirmed
reference, compared privately with a boolean result; do not publish email/account
identifiers or derive a match from the fact that someone completed login. Reload
needs a fresh authoritative setting observation, not hasCredits=false. Do not treat
reset credits as spendable credits, earned resets or token allowance.

Runtime SHA-256 remains
`3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022`;
configuration SHA-256 remains
`cc17cdda3adcfb03b4db6035a8e8cfa3b7d6fb6f3420bfdd7f23382c346d1428`.
These hashes must be refreshed before dispatch. Actual model context, hidden service
behavior and authenticated full-client process cleanup have not been observed.
Native standalone timeout/descendant controls remain prior evidence, not a live
model-run cleanup receipt.

## Exact toy settings proposed for review

Catalog returned `gpt-6-astra` as default, with supported efforts low, medium,
high, xhigh, max and ultra. Propose **gpt-6-astra / medium / standard speed** for
this toy only. Medium is explicitly advertised. The catalog defaultServiceTier
is null; the only additional advertised tier is priority/Fast with increased usage.
The pinned TurnStart schema documents `serviceTierForTurn="default"` as standard
speed. That is a supported request setting, not evidence of an executed model
response or a catalog immutable snapshot. Use it explicitly and refuse drift;
do not select priority or another model. No study-arm setting is changed here.

The only prompt is exactly:

> Use one shell tool invocation to print TELEMETRY_OK, then reply DONE. Do not read or write files, use network tools, or perform any other task.

## Reviewable controller state machine (not implemented dispatch)

1. **PREPARE:** require independent approval of this exact controller/settings,
   original one-attempt authorization and resolved evidence above. Freeze controller,
   prompt, config, binary and sanitized catalog digests in a restricted controller
   record. Use the same isolated worker; no study sources/history/skills mounted.
   Explicitly reject any enabled skill, nonempty integration, policy override or
   approval/elicitation request. Verify configured client retry behavior as well as
   no controller retry; it is not established merely by the outer attempt count.
2. **FRESH CHECK:** within a prospectively accepted freshness window immediately
   before dispatch, repeat account match/auth, numeric zero credits, reload-off,
   ordinaryUsageAllowed, quota/headroom, catalog/settings, hashes and integration
   checks. Compare with the prior observation and reject changed/unknown/stale or
   positive billing evidence. Percentages stay percentages; do not convert to
   tokens. Historical receipts in this document are unusable for dispatch.
3. **RESERVE ONCE:** before any thread/turn request, exclusively create and fsync a
   fixed controller-only attempt marker (`O_CREAT|O_EXCL`, mode 0600). Persist the
   reviewed intent and receipt digests. Never delete/reuse the marker automatically.
   Any crash, uncertain send or lost response after reservation consumes the attempt
   operationally and requires review; never retry to discover whether it ran.
4. **BOUND:** start an independent 60-second monotonic whole-tree watchdog before
   starting the client/session. Use the already tested process/PID-namespace boundary;
   termination must cover descendants and relay cleanup, not just a parent PID.
   Fresh ephemeral session only, no resume/fork, no study context, no enabled skills.
   Exactly one turn/start with the prompt above, explicit medium effort, candidate
   model and standard tier. No policy override or fallback. No further turn, retry,
   reconnect/replay or auto-continuation is allowed. This step has no executable
   implementation in this review artifact and must not be improvised at dispatch.
5. **CAPTURE AND STOP:** capture native events in restricted controller storage;
   never execute captured code. Accept only one unique native shell command with
   the approved constant-print action, exit 0, exact TELEMETRY_OK stdout, no unexpected
   stderr and final DONE. A different action/tool/output, extra call, failure,
   malformed/missing/truncated event, unexpected prompt or timeout stops qualification
   immediately. Deduplicate lifecycle IDs; retain original event ordering privately.
   Receipt disagreement fails, never zero-fills or silently normalizes away evidence.
6. **POSTCHECK:** before declaring success, repeat account/billing/quota observations
   and verify zero unchanged spendable credits and reload off. Record input/output/
   cached-input counts from native terminal usage with original field names/units;
   cached input is a subset. Reasoning usage stays null if unsupported, not zero.
   Reconcile tool start/end/ID/result with independent process/marker evidence.
   Missing postcheck or inconsistent totals means failed/unknown, never retry.
7. **CLEANUP:** terminate/verify the complete process tree, close the temporary
   controller route and stop the guest. Keep the one-shot marker even on failure.
   Retain restricted evidence for independent review; publish only sanitized facts
   and hashes. Credential retention/logout is an explicit owner-controlled follow-up,
   never a reason to inspect or copy auth values.

Reservation, lost-response, timeout, extra-tool and malformed-event controller
paths require synthetic tests before any executable integration. No new launcher
was written while required live inputs remain unresolved. This specification
makes the intended one-shot semantics reviewable without suggesting runnable
readiness or silently replacing native telemetry with an adapter.

## Current handoff

Resolve owner account match, fresh reload-off evidence, a reviewed included-headroom
threshold and client retry behavior; review the explicit model/effort/standard-speed
proposal. Then independently review and test the bounded controller implementation
before separately directing dispatch. No additional sign-in is requested now.
No single observation is a provider-enforced spend cap; the shared-account race
remains. The guest was stopped after metadata and native controls, with no transient
route, device flow or model process intentionally retained. Authentication remains
in its protected dedicated store for the next authorized check.
