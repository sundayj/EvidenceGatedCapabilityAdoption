# Authenticated preflight and one-attempt controller review

**Current status:** the original attempt remains consumed with no retry. The
newly authorized instrumented toy has a distinct, not-yet-staged activation for
independent coordinator review: [exact handoff](TOY-INSTRUMENTED-ACTIVATION.md).
Ordinary dispatch remains closed. All activation instructions below are historical
and must not be used to repeat the consumed attempt. See the
[sanitized postmortem](TOY-ATTEMPT-POSTMORTEM.md).

## Final staging corrections: trusted PATH and exact bundled-helper warning

The two verified staging failures are corrected without installing anything or
changing the worker profile. The controller now supplies the fixed trusted PATH
`/usr/sbin:/usr/bin:/sbin:/bin`, which includes the existing squid/ip executables;
the worker still receives its original minimal PATH. Native worker startup uses
`--strict-config`. No host/profile PATH is inherited.

The installed root-owned mode-0755 helper
`/opt/codex/codex-resources/bwrap` has SHA-256
`01fb705f067bd5365b63d8ad2323a61c8d007733ca5e649437e086f3fb9935d8`.
It reports `bubblewrap built for Codex`. Its bytes exactly match the bwrap member
of the retained `@openai/codex` version `0.154.0-linux-x64` package archive, SHA-256
`e27c83a49e6031685ee7f956c12aad5f16484d3a80181dd3fea930fb96b3832b`.
That same archive's native binary matches the already reviewed CLI pin. This is
local retained-package provenance verification, not a new download or signature
attestation. Both controller and worker now verify the helper's bytes, root owner,
exact mode and absence of a symlink before accepting its use.

The startup reader admits at most one exact `configWarning` body: the known
missing-PATH-bubblewrap warning ending with "Codex will use the bundled bubblewrap
in the meantime.", with details=null and no extra fields. The full constant is
`BWRAP_WARNING` in toy_dispatch.py. Changed summaries/details, extra fields,
duplicates and any warning after turn submission refuse. The variable native
transport timestamp is normalized by the existing framing reader. No general
warning suppression or privilege relaxation was introduced.

Twenty-two focused tests passed, including the positive warning and all those
negative cases. A no-reservation copy of the fixed route driver substituted the
allowlisted no-turn checker for the worker invocation; route setup/namespace/
privilege reduction/teardown were otherwise the same. It used the newly fixed
controller PATH and the staged dispatch module's helper check and startup reader.
Strict initialization and config/read passed with exactly one accepted warning.
Separate known static native command/exec controls (no thread or turn) confirmed
protected auth-file readability denied without reading its values, synthetic
credential/grader/prior markers denied, host mount/relay hidden, scratch write
denied and a positively reachable controller listener denied inside the tool
sandbox. Owning-context synthetic-marker reads passed. Clean client exit, no
listener/socket, unchanged scratch and empty root-only attempt directory were
verified. The outer no-turn run including cleanup measured 1.068116916 seconds.

The earlier attempted `sandbox linux --help` form was not supported by this pinned
binary (it attempted to execute a command named linux); no model or configuration
change resulted. Qualification used the previously supported standalone native
command/exec path instead. No dispatch or reservation was performed.

The next operational step is the coordinator's fresh matched Usage readback:
record reload-off from the intended account's Settings > Usage, join it to fresh
sanitized zero-credit/headroom metadata and the current staged runtime binding,
review the exact evidence digest, then use the explicit dispatch invocation below.
Do not reuse the prior staging binding after these code changes. The root-only
assembler/template remains blocked with null observations until those facts are
supplied. Post-observations, the 60-second cap, one-turn/no-controller-replay rule,
unknown separate streams and unchanged study guard still apply.

## Exact-run toy dispatch integration (not executed)

From `f331207d962b99009a5fb4e43701c5881496cfcd`, `toy_dispatch.py` adds a separate
explicit exact-run CLI; the study runner, ordinary adapter dispatch_live and
no-turn sender remain closed. `toy_route.sh` reuses the installed proxy config,
Unix relay, network namespace, privilege reduction and native worker profile. It
does not rewrite settings or perform extra endpoint probes. The entire route,
bridge, client and its descendants run inside the existing PID namespace and
independent bounded_process watchdog, capped at 60 seconds including startup.
The controller refuses an occupied route before reserving anything. Cleanup
removes its socket and verifies the listener is gone; the PID namespace contains
even descendants that create new process groups. Guest shutdown remains the final
coordinator step. No live integration invocation was made in this checkpoint.
The route also claims an exclusive root-only `route.claimed` directory before
starting services, so directly repeating that route script refuses as well.

Verification: 21 focused tests passed in 4.834s. The `check-dispatch` CLI passed
eight physical fake-process cases using the new protocol loop, including success,
lost/malformed response, wrong event, 0.8-second timeout, and three preflight
refusals. Timeout including cleanup measured 0.8522191 seconds. Each submitted
case checked exact request count, relay positive-then-negative control, descendant
absence and durable reentry refusal. `sh -n toy_route.sh` passed; the new route
driver itself was not executed. Default live-entry refusal and same-emitter output
delta checks passed. The unchanged study CLI still returned real_launch_disabled.
Proposal/checksum, preregistration and runner were unchanged; whitespace checks
passed. Guest terminated and running-guest list empty.

Offline reproduction after staging the reviewed harness sources in the disposable
guest (including toy_dispatch.py and test_toy_dispatch.py) is:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p 'test_toy*.py' -v
wsl -d EGCA-Telemetry-20261214 -u root -- sh -n /controller/rehearsal/toy_route.sh
wsl -d EGCA-Telemetry-20261214 -u root -- unshare --net python3 /controller/rehearsal/rehearse_supervision.py check-dispatch
wsl --terminate EGCA-Telemetry-20261214
```

The exact-run digest covers the complete fresh evidence record. Runtime binding
covers exact deployed file bytes, native binary, final config, installed proxy
config, prompt, model/medium/default speed and cap. These hashes bind observations;
they do not authenticate provider facts or manufacture owner approval. The trusted
coordinator reviews the code and evidence, then deliberately supplies the digest.
There is no default approval value, manifest enable bit or fallback provider.

Before route startup the controller validates evidence, runtime bytes and the fixed
controller directory, then creates the existing exclusive durable reservation.
The worker receives only that root-owned 0600 evidence file through fd 3, which is
closed before the native child inherits descriptors. Evidence is not model input.
Freshness is checked again before thread/start and immediately before the sole
turn/start. Expiry after reservation consumes the attempt without submission.
There is no loop, reconnect or controller replay. Unknown frames/actions, config
warnings, changed IDs, malformed or lost responses fail closed. Native built-in
connection recovery remains allowed inside the same independent cap. The strict
accepted stream is not a guarantee that an unseen real model turn will pass.

Successful native telemetry returns only whitelisted usage/marker/policy fields,
separate streams=null, and status=awaiting_fresh_post_observations. No raw events,
identifiers, server diagnostics or exception strings are printed. A protected
outcome records controller timing/binding. `finalize` requires fresh matched
post-observations after cleanup and writes a new exclusive post receipt. It cannot
submit or repeat a turn and never marks study readiness true. Failure, ambiguity
or timeout leaves the reservation permanently consumed. Do not clear it to retry.

### Review and activation handoff

Do not run the following dispatch until independent review confirms every
precondition. Install the reviewed files named by `toy_dispatch.FILES` into the
fixed root-owned `/opt/egca-toy` directory, preserving reviewed LF bytes; prepare
root-only `/controller/toy-attempt` without an existing reservation. Keep the
existing signed-in store and final config unchanged. No arbitrary command, path
or provider is accepted from evidence. The installed route script is executable
only through the explicit controller action in this workflow.

Build the restricted evidence JSON with these exact fields (unknowns must remain
null/false and will refuse):

- kind: `one_resource_bounded_toy`.
- runtime: binary/config hashes equal the existing pinned constants; files maps
  every `toy_dispatch.FILES` name to its installed SHA-256; proxy_config is the
  reviewed installed proxy config SHA-256; prompt is SHA-256 of `adapter.PROMPT`
  UTF-8 bytes; model=`gpt-6-astra`, effort=`medium`, speed=`default`, cap_seconds=60.
- pre: the existing `toy_controller.fresh` schema, with binding equal to
  `toy_dispatch.binding(runtime)`, numeric zero credits, ChatGPT-only and intended
  owner-match booleans, reload_off=true, ordinary_usage_allowed=true, actual
  applicable window percentages/resets and the sanitized source-evidence SHA-256.
- ui: source=`owner_settings_usage`, observed_at=actual UTC Unix seconds,
  binding=same runtime binding, matched_account=true, reload_off=true.
- qualification: runtime, tool_isolation, controller_route, integrations,
  session_separation and catalog, all explicitly verified true for this exact run.

For the UI observation, have the owner view the already matched account's
Settings > Usage read-only immediately before dispatch, confirm auto-reload is
off, and record that actual observation time and runtime binding in `ui`. Do not
infer reload from zero credits, use an old confirmation, capture card information,
or change a setting. The coordinator joins this fresh observation to the separately
fresh sanitized account/credits/headroom receipt. Both must be at most 30 seconds
old at submission; each exposed usage percentage must be 0..10 with reset more
than 60 seconds ahead. This is the existing conservative observation policy, not a
spend cap or token conversion. No synthetic example is acceptable live evidence.

In the disposable guest, compute the exact digest using
`runner.digest(runner.canonical(json.load(...)))` over that reviewed JSON, then use
the following explicit invocation (placeholders must be replaced by the coordinator;
no activation values were generated here):

```sh
python3 /opt/egca-toy/toy_dispatch.py dispatch --evidence /controller/fresh-toy-evidence.json --reviewed-exact-run <CANONICAL_RECORD_SHA256>
```

After process/relay cleanup, obtain new matched read-only billing/UI observations,
with the same runtime binding and observation times after the recorded finish.
Use the same record schema and its new canonical digest for:

```sh
python3 /opt/egca-toy/toy_dispatch.py finalize --evidence /controller/post-toy-evidence.json --reviewed-exact-run <POST_RECORD_SHA256>
```

The CLI returns status JSON and exit 2 conservatively; do not interpret nonzero
exit as permission to rerun. Stop the guest after checks. The exact activation
code and route driver require independent review; they were not exercised with a
real client/route here. Fake protocol tests and physical fake-process cleanup
qualify the implemented branches, not real model event compatibility or fresh
account state. No additional infrastructure or account action is needed for review.

## Native no-turn startup and prospective toy evidence decision

Starting at `44973a42b90500c341da7213636199df81defccc`, the owner selected
**Use combined output for the toy check**. This supersedes the unapproved status
in the historical checkpoint below, solely for the unrelated toy. The accepted
criterion remains exact native command/cwd/IDs, zero integer exit code, combined
TELEMETRY_OK, final DONE and complete consistent native usage. Separate stdout,
stderr and independent model-output stream proof remain unknown. Independent OS
watchdog/cleanup evidence is separate. No study evidence criterion changed.

The historically named `validate_combined_proposal` now identifies the approved
`toy_combined_output_v1` evidence policy, while still requiring explicit synthetic
opt-in and returning runnable=false and approved=false (dispatch is not approved
by a validator). The default separate-stream validator is unchanged. No live
entry point or model submission was enabled.

`rehearse_supervision.py check-native` starts the exact pinned binary under the
existing bounded supervisor with a new empty HOME/CODEX_HOME and an isolated
network/PID namespace. It checks that only loopback exists, supplies no proxy or
credential environment, and creates no provider relay. It uses stdio JSON lines.
The only native messages permitted by `send_frame(..., real=True)` are the exact
initialize, initialized, account/read(refreshToken=false), config/read frames.
Any thread/start, turn/start, login or modified frame calls the unconditional
`dispatch_live` refusal before writing bytes. This is the concrete review point
for future activation; no runtime flag or synthetic approval opens it.

Observed: binary SHA-256
`3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022`,
initialize version 0.154.0, signed_out=true, config_read=true,
remote_control_disabled=true, two notifications (one configWarning),
native_clean_exit=true, descendants_absent=true, thread_or_turn_sent=false,
live_gate_open=false. Outer elapsed time including cleanup: 1.971454982 seconds.
The 15-second no-turn watchdog was not reached. No identities or warning text
were published. Temporary captures and temporary home are removed after cleanup;
the existing signed-in guest store and final probe config are untouched.

Negative findings preserved: an absent temporary CODEX_HOME initially caused EOF;
creating the empty directory fixed setup. Strict framing then rejected native
`emittedAtMs` and the remote-control status notification. The reader now validates
the nonnegative integer transport timestamp, removes it from normalized events,
and explicitly accepts the two observed no-turn notification types. Remote control
must report disabled. Unknown notifications, server requests, error responses,
wrong IDs, malformed JSON and EOF still refuse. The config warning is recorded,
not interpreted as approval: configuration_qualified remains false. This empty
profile is not the authenticated final-config qualification.

The same response reader handles the fake server's initialized handshake and an
item/started notification arriving before turn/start response. All thread/turn
traffic stays in that known fake process; native tool-event compatibility is not
observed without a turn. Fake post/pre billing remains synthetic. Native startup
does not prove authenticated integration inventory, route operation, actual model
events, model context or usage fidelity. No live dispatch adapter is claimed.

After staging the files with the commands below, the additional tested entry point is:

```powershell
wsl -d EGCA-Telemetry-20261214 -u root -- python3 /controller/rehearsal/rehearse_supervision.py check-native
```

Activation handoff: review the closed `send_frame`/`dispatch_live` boundary and
explicitly integrate the approved authenticated runtime, fixed reservation and
independent 60-second supervisor before any future send. Preserve the one-turn,
no controller replay and built-in-recovery-only restrictions. Immediately refresh
runtime/config, isolation and authenticated metadata as in the checklist below.
Owner reload-off evidence is a **fresh read-only owner UI observation**, not a
mechanically established fact or an inference from zero balance. Record its
observation time and binding to the intended account/runtime alongside fresh zero
credits and allowance/headroom fields; absence or staleness refuses. Refresh the
post-observations too. Do not change billing settings. These evidence and live
integration checks remain outstanding; the combined-output decision is resolved.
Final verification: 15 focused toy tests passed in 4.554s; all eight fake-process
cases passed with the new initialize/notification framing (timeout including
cleanup 0.852398689 seconds). The guest was terminated and the running-guest list
was empty. Whitespace checks passed and proposal/checksum, preregistration and
study runner remained byte-identical to the starting commit.

## Joined fake-process checkpoint (after ac62a04)

The existing rehearsal now calls the native adapter's exact request builders and
shared native event validator through real subprocess pipes under the existing
bounded supervisor. It also calls the existing fresh predicates and durable
reservation before creating the fake server or relay. No generalized transport,
native app-server startup or live entry point was added. Known test fixtures supply
all fake events and billing observations; the synthetic clocks are not fresh live
evidence. This is deliberately a partial native protocol rehearsal, not proof of
initialize/authentication, unsolicited-event compatibility or live connectivity.

The optional `validate_combined_proposal(..., synthetic_opt_in=True)` checks the
same exact native command, cwd, event IDs, exit, combined marker, final text and
usage as the default validator. Its receipt explicitly says approved=false,
runnable=false, stdout=null, stderr=null, independent_tool_stream_proof=false.
Omitting the opt-in refuses. No caller of the existing default validator or
`review_attempt` selects this alternative. `dispatch_live` still always refuses;
the study launcher is unchanged. The alternative remains unapproved.

Eight joined CLI cases passed. Success, lost response, malformed JSON, wrong
thread event and timeout each recorded exactly one fake turn submission, verified
exact request parameters, cleaned the relay/descendants and refused reentry
without changing the request log. Unknown reload, stale observations and missing
headroom refused before fake process creation or reservation. Timeout created a
setsid descendant and expired at the 0.8-second test deadline; measured supervisor
elapsed time including cleanup was 0.8522141 seconds. The other four measured
durations were 0.4668804, 0.3654863, 0.3150897 and 0.3150009 seconds respectively.
These timings come from the outer process supervisor, not fake events. They are
not a separate tool-stream receipt. The cap triggers termination; reaping takes
additional time. Eleven focused unit tests passed in 5.534s, including default
alternative refusal and wrong command/output/exit/final/missing-usage negatives.

### Future activation checklist (not activation authorization)

1. Independently review this commit and decide the toy-only combined-output
   proposal. Until separately accepted and a live integration reviewed, leave
   both dispatch guards closed. Never replace the historical study manifest.
2. Refresh exact binary/config digests, authenticated effective integrations,
   isolation and approved toy settings against the existing final-config receipt.
   Verify the existing controller route and protected tool boundary with harmless
   controls. No host credentials or study context enter the worker.
3. Obtain trustworthy current owner-match/ChatGPT-only, numeric zero credits,
   reload-off and all applicable allowance-window evidence. Bind those observations
   to the exact runtime/config/prompt and check immediately before reservation
   and submission: age at most 30 seconds, each exposed used_percent integer 0..10,
   reset beyond the 60-second cap, ordinary usage explicitly allowed. Unknown,
   stale, positive or changed billing inputs refuse. This existing conservative
   percentage predicate is not a token budget or enforceable spend guarantee;
   applicability of all reported windows still requires review. Coordinate fresh
   owner UI reload/headroom evidence separately; do not reuse these fake records.
4. Before any future send, durably reserve the fixed authorization directory;
   never clear it on error. Independently supervise the complete controller,
   server and relay process tree with the approved 60-second cap. Submit at most
   one turn; built-in connection recovery may occur inside it, but the controller
   must not reconnect/replay or retry an ambiguous/lost/malformed response.
5. Require exact accepted event/marker/usage criteria and fresh post-observations.
   Stop on deviation; never reinterpret missing data as success. Preserve sanitized
   refusal/ambiguity outcomes and reservation. End the relay and whole process
   tree on success, refusal or timeout; verify no descendants/routes remain, then
   stop the disposable guest. A cleanup failure blocks further action.

The static rehearsal does not implement this authenticated live checklist. The
remaining activation work must review native startup/event handling and wire real
fresh evidence without weakening refusal. No inference or provider call was made.

## Physical fake-server rehearsal and remaining receipt decision

From `cd949bd3de74fb7edc441d0e600625ce949f995e`,
`rehearse_supervision.py` exercises the existing `runner.bounded_process` with
real pipes, a static fake app-server, a dummy Unix relay and the disposable Linux
PID namespace boundary. It never loads Codex or authenticates. A network namespace
contains the whole rehearsal. This is a supervision qualification, not a native
model transport qualification or a new live adapter. The fake protocol sends one
thread/start and one turn/start only to the known local fake process.

Reproduce from the repository in PowerShell, using the existing disposable guest:

```powershell
wsl -d EGCA-Telemetry-20261214 -u root -- install -d -m 700 /controller/rehearsal
$files = @('runner.py','preflight.py','toy_controller.py','toy_native_adapter.py','test_toy_controller.py','test_toy_native_adapter.py','rehearse_supervision.py')
foreach ($file in $files) {
    Get-Content -Raw (Join-Path research/harness $file) | wsl -d EGCA-Telemetry-20261214 -u root -- sh -c "tr -d '\r' > /controller/rehearsal/$file"
    if ($LASTEXITCODE -ne 0) { throw 'staging failed' }
}
wsl -d EGCA-Telemetry-20261214 -u root -- unshare --net python3 /controller/rehearsal/rehearse_supervision.py check
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p 'test_toy*.py' -v
wsl --terminate EGCA-Telemetry-20261214
```

Four cases passed: success (exit 0), lost response (exit 4, no replay), mismatched
thread event (exit 5), and forced timeout (0.8 seconds rather than waiting 60).
The ten focused toy controller/adapter tests also passed in 4.411s. Git diff
whitespace checks passed; the historical proposal SHA-256 remained
`e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba`.
Proposal/checksum, preregistration and runner had no changes from the starting commit.
Every case positively connects to its dummy relay before checking refusal after
cleanup. Timeout positively records creation of a descendant in a new session;
the PID namespace prevents that process-group escape from surviving. An outer
process-table check finds no matching server, relay or descendant after each case.
Temporary synthetic captures are removed by TemporaryDirectory. This uses the same
timeout helper as the proposed 60-second boundary, but does not measure a live
60-second run or exercise the authenticated provider relay. The existing WSL
unknown autoMemoryReclaim-key warning was observed; no setting was changed.

The OS supervision/connection observations are independent of the fake server's
JSON emitter. Request count and fake event contents are synthetic same-emitter
evidence. Neither is independent proof of a native tool's separate output streams.
The pinned local v2 schema states ItemCompletedNotification commandExecution
aggregatedOutput is aggregated from stdout and stderr. Its
CommandExecutionOutputDeltaNotification has delta/itemId/threadId/turnId and no
stream label. CommandExecOutputDeltaNotification and CommandExecResponse do expose
separate streams, but for controller-issued command/exec, not the model's native
commandExecution item. Re-executing the marker there would not prove the model
call's streams. App-server process stderr is diagnostic output, not tool stderr.
Hashing native events establishes integrity only, not an independent receipt.

Smallest proposed acceptance change, **not applied or approved here**: for this
toy alone require the exact native command/cwd/IDs, zero exit, exact combined
aggregatedOutput TELEMETRY_OK, final DONE and complete native usage; explicitly
record separate tool stdout/stderr as unavailable. Keep independent OS timeout,
tree/relay cleanup evidence distinct. This would qualify native event and usage
capture, not independently observed tool streams. If separate streams remain a
requirement, dispatch remains blocked; no proportionate existing source was found.
The adapter's current receipt requirement and both live launch guards stay intact.

No credentials, account metadata or provider routes were accessed in this
rehearsal. Previously verified owner match need not be inferred again from login.
Fresh reload-off, zero spendable credits and included-headroom observations must
still be coordinated and rechecked immediately before any separately reviewed
dispatch; this rehearsal supplies none of them. Guest stopped after checks.

## Prospective retry decision and native adapter checkpoint

Owner decision after `671fceeb5e0360727933a116ba2b5deb55a69457`: normal built-in
connection recovery is permitted **inside one Codex turn and the same independent
60-second wall-clock cap**. This supersedes the earlier requirement to disable
built-in connection retries. It does not permit a second turn submission, controller
reconnect/replay, another attempt, interactive escalation or paid usage. No provider
override was installed; the previously documented override rejection remains evidence.

`toy_native_adapter.py` now builds pinned native thread/start and turn/start request
objects and checks native-shaped item, terminal and usage events. Explicit toy-only
settings are gpt-6-astra, medium, serviceTierForTurn=default, ephemeral thread,
named egca-guarded permissions and never/user approvals. No study-model decision
is implied. No raw reasoning events are requested. It reuses the durable fixed
reservation and fresh predicates. Lost thread or turn responses consume the local
reservation and never replay. The model prompt is unchanged.

The only implemented transport is an in-memory FakeTransport; live transport types
are refused and dispatch_live unconditionally refuses pending coordinator review.
No real thread/start or turn/start has been called. This separates review of native
mapping from enabling a real subprocess/channel. Fake cleanup flags test controller
obligations for both tree and relay; physical known-child cleanup is tested by the
existing bounded helper. **A real independently supervised whole-tree/relay watchdog
is still required in a reviewed live transport.** Passing a synthetic end timestamp
does not implement or certify that watchdog. This checkpoint must not be called a
live-ready adapter.

Ten controller/native tests passed in 4.625s using:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_toy*.py -v
```

Coverage includes one simulated submission, durable reservation across reentry,
lost responses, wrong IDs/actions/outputs, missing terminal usage, unknown/stale
billing refusal before submission, deadline refusal and cleanup obligations.
The native validator deliberately refuses unrecognized events and repeated usage
updates pending review; live stream compatibility is not yet demonstrated. Native
command `aggregatedOutput` combines stdout and stderr per the pinned local schema.
The adapter requires an independent bound stream receipt for separate stderr proof,
rather than inventing it from aggregatedOutput. That evidence source remains to be
qualified, or the receipt criterion must be prospectively resolved before dispatch.

Authenticated metadata recheck at `2026-12-14T18:51:55.168563+00:00` privately
compared the intended owner-provided address with account/read and returned
**owner_account_match=true**. No address/identifier was printed or committed.
ChatGPT personal-subscription auth, explicit numeric zero credits and backend
ordinaryUsageAllowed=true were observed again. Primary percentage allowance had
positive remaining headroom and a future reset; the proposed <=10% used threshold
was not attested by this deliberately minimal receipt. Zero enabled skills and
the authenticated credential/resource denial control passed. Auto-reload remains
unknown: this metadata has no reload field. These observations must be refreshed
immediately before dispatch, not reused as a launch receipt.

Shortest trusted read-only handoff: in the intended account's already signed-in
ChatGPT UI, use **Settings > Usage** to inspect included allowance/reset times,
credit balance and any automatic-reload setting/detail available there. The
[official usage/credits help](https://help.openai.com/en/articles/12642688)
directs users there and explains automatic reload; it is not evidence of this
account's setting. Record only a timestamped off/not-off/unknown result and
allowance units, bound privately to the matched account. Do not change settings,
purchase credits or open/collect payment details. If the setting is absent, it
remains unknown; do not infer off from zero credits. No new login is requested.
This UI handoff was identified, not performed by this agent.

Guest was stopped after route cleanup; runtime/config hashes remained unchanged.
The original proposal/checksum, preregistration and default study launch guard
remain unchanged. This step issued metadata requests only, not a model request.

## Offline components added after this review

`toy_controller.py` now supplies synthetic-only fresh predicates, a fixed-name
exclusive reservation, strict normalized event/independent-receipt checks and a
one-send simulation. Its only CLI command is `simulate`; there is no live adapter,
provider/subprocess call or method capable of sending/queuing a model turn.
Run its actual CLI/refusal/concurrency/cleanup checks from the repository root:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_toy_controller.py -v
```

Five tests passed (4.861s). Cases include competing reservations (one winner),
reopened or truncated marker refusal, ambiguous send without replay, malformed/
missing/extra events, wrong action/result/receipt, invalid/stale/future data,
missing postcheck, 60-second deadline boundary, and descendant cleanup using the
existing known fake process helper. The physical timeout canary uses a shorter
duration to test the same cleanup helper; no actual 60-second model process ran.
The synthetic stream is intentionally normalized and is not a claimed native
event adapter. Lifecycle mapping and live event fidelity remain unverified.

Reservation writes and fsyncs an exclusive fixed marker before its simulated send;
POSIX additionally fsyncs the directory. Storage failures retain any created
marker and refuse. Caller must supply one controller-owned state directory per
authorization: choosing a new directory cannot be prevented by this isolated
component. Filesystem power-loss durability, hostile state-directory tampering and
deployment into a future controller are not qualified by these process tests.
No consumed marker is automatically deleted, including after ambiguous results.

Proposed conservative headroom policy for review: freshly observed (at most 30
seconds old), ordinary included usage explicitly allowed, each declared applicable
percentage window at most 10% used and observed reset later than the entire
60-second cap. Require an exact prospectively declared window inventory; the
component checks pre/post inventory equality but cannot know omitted provider
windows. The observed primary window is not proof that no other applicable limit
exists. This is an intentionally conservative operational threshold, not a token
conversion or proof the task fits. If guaranteed capacity is required, the missing
metric is authoritative remaining included capacity for this model/task plus a
bounded request/output allocation; current percentages do not supply it. No reset
or earned credit is inferred. The new threshold is not retrospectively applied
to historical observations or installed as an approved live policy.

Minimum account handoff: owner compares the active account displayed in the
protected login/account metadata against their intended subscription account;
controller records only a verified-match boolean, timestamp and restricted receipt
digest bound to the worker. Do not inspect host credentials or publish identifiers.
Minimum reload handoff: owner opens the authoritative billing/credits settings for
that same account and observes auto-reload explicitly off, without changing it;
bind the timestamped observation to the same account/worker. Missing/ambiguous UI
or inaccessible metadata stays unknown. Neither zero credits nor login implies
reload off. Refresh these observations before dispatch; they remain point-in-time.

Client retries are separate from the controller's single simulated send. The
[official config schema](https://developers.openai.com/codex/config-schema.json)
documents `model_providers.<id>.request_max_retries` as failed-HTTP-request retries
and `stream_max_retries` as dropped-stream reconnect retries. Both accept zero.
`stream_idle_timeout_ms` is an idle timeout, not a whole-attempt deadline. A bounded
no-network, no-turn pinned 0.154.0 strict app-server check attempted temporary
zero-retry overrides and `features.unbounded_connection_retries=false`. It failed
before initialize: `model_providers contains reserved built-in provider IDs:
openai. Built-in providers cannot be overridden.` Diagnostic exit was 1. No
readback was obtained and no override persisted. The error suggests a custom
provider, which was deliberately not substituted. Thus the documented fields do
not establish control of the pinned built-in ChatGPT transport. A future integration must
verify that the exact active ChatGPT provider honors the overrides and no other
retry layer replays a request. Never assume a controller reservation alone disables
client HTTP/stream retries, or silently replace the built-in provider to set them.

Guest stopped after the offline schema/readback check. No account/provider request,
sign-in, model turn, inference, study modification or purchase occurred in this
component pass. Earlier unresolved authenticated observations remain unresolved.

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
