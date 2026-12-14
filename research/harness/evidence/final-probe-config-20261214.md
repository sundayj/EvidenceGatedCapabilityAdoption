# Final offline probe configuration and owner handoff

Started clean at `3f5100c33d1e0fd8f02b547a4c35d4b9cba297e5`.
Only the dedicated disposable worker configuration changed; no global settings,
authentication, study settings or launcher changed. No model turn was started.

## Supported settings and observed behavior

Set top-level `approval_policy = "never"` and `approvals_reviewer = "user"`.
The latter selects no automatic reviewer; under `never`, no reviewer should be
invoked. Set `features.remote_plugin`, `features.tool_suggest` and
`features.auth_elicitation` to false. The pinned 0.154.0 app-server accepted strict
config startup and `config/read` returned exactly these values. No switch was
invented or silently ignored in the effective readback.

One diagnostic returned an explicit limitation: `codex --strict-config features
list` reports that strict-config is unsupported for features. Validation therefore
used the supported strict app-server startup and config/read, not that failed
command. This failure was not treated as successful validation.

Signed-out, no-route inventory again returned no MCP servers, no local plugin
marketplaces or errors, no apps, and zero enabled skills. Native `command/exec`
used the same named profile and empty workspace, without creating a thread/turn.
The controller rejected unexpected server requests rather than approving them.

| Static native control | Result |
| --- | --- |
| Exact marker | exit 0, stdout TELEMETRY_OK, zero approval requests |
| Attempted read of synthetic protected credential marker | exit 1, zero approval requests |
| Attempted workspace write | exit 1, zero approval requests |
| Tool connection to controller's positively reachable local listener | exit 1, zero approval requests |
| Native timeout, child `sleep 77`, timeoutMs=1000 | exit 124, independent check found no surviving child |

These demonstrate configured no-prompt behavior and fail-closed resource denials
on the tested native standalone path. They do not simulate a model-originated
escalation request or prove every model-facing path; no such turn was authorized
or created. Keep `never` fixed in any prospective session, accept no policy/profile
override, and abort any unexpected approval/elicitation request. The resource
revision still allows other sandboxed commands before outcome detection; it does
not restore the rejected exact-argv security claim.

## Combined transport recheck and final freeze

Repeated the previously retained credential-free combined route probe without
rewriting config. Controller provider HTTPS checks both returned `200/200/0`
(CONNECT/HTTPS/TLS). Six disallowed proxy cases returned 403; direct provider-IP
access failed. The actual CLI sandbox could print its positive marker while
protected canaries and the live relay remained inaccessible to tool commands.
Owning-context canary readability passed. Login status remained signed out.

Final dedicated config SHA-256:
`cc17cdda3adcfb03b4db6035a8e8cfa3b7d6fb6f3420bfdd7f23382c346d1428`.
Pinned CLI binary SHA-256 unchanged:
`3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022`.
Scratch was empty, temporary route listener stopped, and guest stopped. No tokens,
credentials, personal paths or raw provider records are included in this receipt.

## Concrete handoff, not an instruction to execute now

The three reversible feature gaps and unset approval configuration are closed.
The revised resource-bounded proposal can now be presented for owner review with
its existing residual risks; no further hypothetical blanket no-tools proof is
claimed. The previous conditional exact-command approval is not reused.

1. After explicit authorization for the revised scope and fresh authentication,
   restart the same guest and protected controller-only route. Verify both hashes,
   named profile, effective never/user settings, disabled features, empty scratch,
   zero enabled skills and empty integrations. Do not modify them to make login pass.
2. In that protected controller environment, expose the pinned CLI's supported
   `login --device-auth` interaction directly to the owner. Only `login --help`
   was checked here. No code or device flow was initiated; no browser action is
   currently waiting. Do not sign in through the host profile or tool sandbox,
   read credential values, copy tokens, or use API/access-token login options.
3. After owner completion, verify account identity/auth mode through supported
   sanitized metadata and repeat tool denial of the credential store without
   reading its contents. Recheck integrations after authentication: signed-out
   empty inventory alone does not certify the authenticated inventory.
4. Obtain fresh explicit unchanged zero spendable credits, auto-reload off and
   included headroom with observed units/windows; reject missing/stale/positive
   or changed evidence. Resolve and freeze actual supported model/effort/speed
   under the prospective identity policy. No alias becomes an immutable snapshot.
5. Only after these conditions and revised authorization, consider the one
   60-second native-shell probe. Keep process-tree deadline, no retry, exact outcome
   and receipt acceptance, pre/post billing observations and restricted capture.
   Unexpected actions, prompts, policy drift or telemetry gaps fail and stop.

No fresh billing, authenticated transport, model context or live telemetry was
verified here. Shared-account races remain; observations are not a spend cap.
The original proposal/checksum, preregistration, study launch guard, smoke/pilot
status and human-review prerequisites remain unchanged.
