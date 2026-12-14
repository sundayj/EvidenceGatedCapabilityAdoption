# Signed-out integration inventory and combined route checkpoint

Started clean at `2d94156c45813322ce8e2d2a37fbac7459f72bb7`.
No login, model session/turn, inference, purchase or study change. This checkpoint
does not consume or reinterpret the previous conditional probe authorization.

## Actual local inventory

Used pinned Linux Codex 0.154.0 in the existing disposable worker, its exact
dedicated home/configuration and empty workspace, as the unprivileged worker.
Inventory ran in a network namespace with no external route. Requests used the
locally generated schema; no unknown RPC name was retried as a guessed alternative.
After stdio initialize/initialized, these supported no-turn requests returned:

| Request | Sanitized result |
| --- | --- |
| CLI `mcp list --json` | `[]` |
| `config/read`, cwd isolated workspace, includeLayers=false | no configured MCP servers; plugins empty; hooks null |
| `mcpServerStatus/list`, detail=full, limit=100 | data empty, nextCursor null |
| `plugin/list`, marketplaceKinds=[local], forceRefetch=false | marketplaces empty, marketplaceLoadErrors empty, featuredPluginIds empty |
| `app/list`, forceRefetch=false, limit=100 | data empty, nextCursor null |

There was no pagination to follow. Plugin listing deliberately covered local
marketplaces, not remote catalogs; disabled apps returned no available app inventory.
This is successful empty inventory, not a suppressed failure or claim about what
a later authenticated account could discover.

Effective config confirmed the named read-only workspace profile, minimal system
reads, explicit synthetic credential/grader/prior-run/relay denials, and network
disabled. Web search was disabled. apps, browser_use, computer_use, image_generation,
multi_agent, view_image, sleep_tool, code_mode_host and memories were false.
No host Windows mount or standard Docker/Podman socket was present in the guest.
These are scoped checks for known bridges, not an exhaustive host-channel proof.

Important qualifications: approval_policy and approvals_reviewer were null in the
returned config, so this receipt does not establish a final effective approval
decision or privilege-escalation behavior. remote_plugin, tool_suggest and
auth_elicitation were true; remote_control was false. The former are feature
capabilities, not evidence of installed/running privileged integrations. They
must not be silently reported as disabled. No model-facing request was inspected.

## Credential-free combined provider/tool check

Reused the retained static provider-route probe, preserving the current config:
replaced its fresh-home mkdir with an existing-home assertion, removed its config
creation block, and changed the scratch marker write into stdout plus removal of
the corresponding file read. No study input or credential was supplied. The local
derived script SHA-256 is
`0d9f015042feb7f08a1548057f34d0f652ab0beb903dff88980407df2022be62`.
Transport implementation details remain in the local credential-free staging
script, not in an agent/reviewer bundle.

Observed together in the same static check:

- Controller-side allowed provider HTTPS checks: CONNECT/HTTPS/TLS `200/200/0`
  for both tested endpoints, without authentication or inference.
- Six disallowed proxy cases: 403; direct provider IP without the route: denied.
- CLI version 0.154.0, login status signed out.
- Actual `codex sandbox` under the configured profile: protected synthetic files
  and route socket inaccessible, connection to the live local provider relay
  denied, stdout positive marker succeeded. No workspace write was needed.

The existing native `command/exec` resource and timeout receipts in
[the revised probe proposal](../MODEL-TELEMETRY-PLAN.md) remain separately scoped;
the combined test here used the CLI sandbox entry point, not a model tool call.
It establishes that a live credential-free controller route and tool-network
denial coexist in this tested profile. It does not prove authenticated transport
completeness, enforce billing, or measure model/tool/token telemetry.

Configuration digest before/after remained
`0a68f90b3611b7351d57c7d1fe191ef7f86d78339986f5ed32eb782dc4fb7d3e`;
CLI binary digest remained
`3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022`.
The scratch remained empty, the temporary route listener stopped, and the
disposable guest was stopped. Existing distributions were not changed.

## Decision for review

There is enough scoped evidence to **present the revised resource-bounded proposal
for conditional owner approval**, rather than continue demanding an unobservable
blanket assertion that no tools exist. No installed/running MCP, app or local
plugin integration was found. This is not clearance to sign in or execute now.

Before dispatch, freeze and verify explicit refusal of privilege escalation
(rather than relying on the unset approval fields), and explicitly resolve the
remaining discovery/auth-elicitation feature settings in that final configuration.
Recheck the resulting effective config/inventory and resource controls if changed.
These are specific remaining configuration gaps; no custom adapter or new runtime
is proposed. The owner must accept the documented possibility of other sandboxed
commands under the revised scope, with fail/no retry on any unexpected action or
receipt. Model-context/skill and complete tool-request coverage remain unobserved.

Fresh owner-mediated authentication, account match, explicit unchanged zero credits,
auto-reload off, included headroom, exact model/effort/speed and post-attempt receipts
remain conditional dispatch requirements under the observation policy. They have
not been refreshed here. Shared-account races and the limits of point-in-time
billing observations persist. Smoke/pilot, preregistration, proposal/checksum and
the actual launch guard are unchanged. No real reviewer readiness is inferred.
