# One instrumented toy attempt: coordinator review handoff

**CONSUMED — no retry or further activation.** The coordinator executed the
42f6bd4 instrumented attempt once. All activation instructions below are historical.
See [sanitized outcome](TOY-INSTRUMENTED-OUTCOME.md).

Prospective owner decision: after the historical 12%-used hold under the 10%
ceiling, the owner authorized proceeding at 20:16 Eastern on December 14, 2026.
The pending instrumented toy now permits at most 15% used in **each** observed
window. Attribution to concurrent work is unknown. This is not a token conversion
or spend guarantee. Historical `fresh` remains at 10%; only the instrumented
dispatch guard uses the new fixed ceiling. All other predicates remain unchanged.
The older 10% instructions below are retained as historical evidence and are
superseded only for this pending instrumented toy. No study change or dispatch
is authorized by this document itself.

This is the prospective activation for the owner's newly authorized, separately
instrumented toy check. It is not a study run. No actual reservation, guest
startup, route, client session or inference occurred while preparing this change.
The earlier consumed attempt and its receipts remain untouched. Its submission
and inference ambiguity is not resolved by the new diagnostics.

## Fixed activation and staging

The ordinary `dispatch` and `worker` commands still refuse unconditionally. The
new explicit `dispatch-instrumented` command is reviewable code, not permission
to bypass the coordinator's independent review. It uses only the fixed new
`/controller/toy-attempt-instrumented-01` directory and the separate code location
`/opt/egca-toy-instrumented`. Never point either to the historical attempt or
remove a reservation. Refuse any nonempty new attempt directory before reserving.

After independent code review, export the exact LF Git blobs listed by
`toy_dispatch.FILES` to the new code location, root-owned and not worker-writable.
Create the new empty root-owned mode-0700 attempt directory. Preserve the old
installed files and attempt. Verify all exported SHA-256 values, the pinned
binary, bundled helper, final config and proxy config against the reviewed code.
No settings or provider changes are needed. The installed old assembler/status
helpers are not automatically qualified for this new code location or binding.
Update their fixed staging inputs under review; do not reuse the old runtime
binding or any observation timestamp. This checkout has not been staged in the
guest in this pass.

The evidence schema is unchanged: runtime has the exact `FILES` digest mapping,
binary/config/proxy/prompt hashes, model `gpt-6-astra`, effort `medium`, speed
`default`, and cap 60. This is the previously observed toy alias, not a stable
snapshot or study-model choice. Compute `binding(runtime)` with the existing
canonical helper. Bind both the sanitized native pre-observation and matched
owner Settings > Usage observation to that digest. Bind the reviewed invocation
to SHA-256 of the canonical complete evidence record. Keep input outside the
empty attempt directory; the controller exclusively writes its own copy there.

Only after the coordinator verifies the isolated bindings and fresh matched
personal Usage observation, the exact invocation inside the disposable guest is:

```sh
/usr/bin/python3 /opt/egca-toy-instrumented/toy_dispatch.py dispatch-instrumented \
  --evidence /controller/instrumented-pre.json \
  --reviewed-exact-run "$REVIEWED_CANONICAL_EVIDENCE_SHA256"
```

The variable is the independently reviewed digest, not a bypass flag. No command
here was run live. Immediately before dispatch, both observations must be at most
30 seconds old: explicit numeric zero spendable credits, ChatGPT-only matched
personal account, owner-observed reload OFF, ordinary included usage eligible,
all exposed allowance windows integer used-percent 0 through 10 and reset more
than 60 seconds away. Unknown/stale/mismatched/positive evidence refuses. Do not
infer reload from balance, invent missing windows, convert percent to tokens, or
relax the gate if the window cannot be met. These are point-in-time observations,
not an enforceable spend cap; shared-account races remain.

The same exact native prompt, one thread and at most one turn submission are
retained. Only Codex's built-in connection recovery is permitted, inside the same
60-second process watchdog; no controller replay/reconnect/new attempt. The
native command must be exactly `printf TELEMETRY_OK`, combined output exactly
`TELEMETRY_OK`, exit 0, final text `DONE`, with complete consistent native usage.
Other sandboxed commands remain a residual risk, not an exact-argv prevention
claim. Separate stdout/stderr and independent model-output stream proof remain
unknown. Process cleanup evidence is separate.

## Journal and stop conditions

Root opens fixed evidence fd 3 and journal fd 4 before privilege reduction. The
instrumented worker checks the journal's fixed path and existing ownership/mode
validation before entering the native lifecycle. Native children use
`close_fds=True`. The bounded journal contains only enumerated phases/reasons and
monotonic timing. Write intent precedes each send; flush and acknowledgement are
separate. A crash between boundaries stays ambiguous. Missing/torn journals
refuse; never repair them. Successful worker artifacts must have the exact
whitelisted receipt inventory and consistent usage, and the complete ordered
success journal must exist before an outcome is written.

The outer PID namespace/watchdog and existing route trap own client/relay tree
cleanup. Controller checks the owned relay socket and listener teardown, records
cleanup, and never clears the reservation. On timeout, refusal, unknown event,
malformed artifact or missing result: stop, preserve all evidence, no retry.
Exit code 2 alone does not distinguish refusal from awaiting post-observations.
Read only the whitelisted status and journal; never publish raw captures.

After cleanup, obtain fresh matched UI and sanitized native observations again,
with times after the outcome's finish time and the same runtime binding. Use the
existing `finalize --evidence /controller/instrumented-post.json
--reviewed-exact-run <canonical-post-digest>` command at the new code location.
No outcome means no successful finalization; preserve ambiguity and stop. Stop
the guest when safe and verify route/listener removal and guest stopped. Never
start a second turn to obtain missing evidence.

## Offline verification and limits

From repository root:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_toy*.py
.harness-local/venv/Scripts/python.exe research/harness/toy_dispatch.py dispatch-instrumented
.harness-local/venv/Scripts/python.exe research/harness/toy_dispatch.py dispatch
```

Both incomplete CLI calls must return exit 2 and only
`{"runnable": false, "status": "refused_or_consumed_no_retry"}`.
`test_toy_activation` calls the exact CLI handler with synthetic evidence and a
fresh temporary reservation, actual fake framed-server subprocesses, and the
existing journal worker handoff. It covers success, pre-start failure, lost and
malformed responses after write, mismatch, timeout, malformed output artifact,
stale/unknown/positive billing and repeat invocation refusal. Linux root/runtime
and route status are mocked explicitly; the timeout uses the existing OS
supervisor on a harmless sleeping process with a short synthetic deadline.
This is not renewed Linux namespace/relay qualification. Earlier separate POSIX
checks verified reduced-UID fd access, owning-reader positive control,
non-inheritance by a fake native child, and torn/unavailable journal refusal.

Remaining before activation: independent review, exact new guest staging and
binding verification, unchanged authenticated isolation/integration/catalog
checks, and fresh matched pre/post billing observations. No new authorization is
inferred for another attempt. Study launch remains disabled and the historical
proposal/checksum, preregistration and fixtures are unchanged.

Recorded result on the reviewed checkout: 32 focused tests passed in 8.898 seconds;
`git diff --check` passed. Both incomplete toy CLI invocations refused with the
sanitized status above. `runner.py run research/harness/proposed-smoke.json`
refused with `real_launch_disabled`. The proposal Git-blob SHA-256 remains
`e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba`;
its checksum and preregistration tracked bytes also remain unchanged.
`wsl --list --running --quiet` returned no running guests. No guest was started.
Initial cross-platform test setup incorrectly expected POSIX mode bits from a
Windows temporary directory; the test now explicitly mocks the Linux boundary,
without weakening the production check. A fake-process pipe warning was corrected
by closing controller pipe handles after process cleanup. Final tests had no such
warnings. No result here is fresh account, isolation, or native-client evidence.
