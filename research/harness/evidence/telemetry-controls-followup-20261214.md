# Supported-control follow-up: still not qualified for sign-in

Starting commit: `deb18338a20c7bcb5e69b142daa0a416849bacaf`.
The one authorized inference attempt remains unused. No thread or turn was created,
no credential values were accessed, and no provider request was made in this follow-up.

## Skill control resolved at discovery/configuration level

The pinned CLI's generated `SkillsConfigWriteParams` schema supports `path` or
`name` plus `enabled`. Used the actual app-server `skills/config/write` endpoint
to disable each discovered skill in only the disposable worker's dedicated home.
Positive control explicitly enabled one discovered skill and verified discovery;
then all six were disabled. After closing and restarting the app-server,
`skills/list(forceReload=true)` returned six disabled entries, zero enabled skills,
and zero discovery errors. No skill files were deleted or runtime binary changed.

This is supported configuration and fresh discovery evidence. It is not proof of
the actual model request's context: no model-facing session/request was created.
Disabled catalog entries still exist on disk. Do not report that the guest contains
no skills or that model-context exclusion has been observed.

## Exact marker-only boundary remains unqualified

Checked the actual pinned `execpolicy check` entry point, informed by
[official rules documentation](https://developers.openai.com/codex/rules):

| Static case | Actual result |
| --- | --- |
| `prefix_rule(pattern=["printf", "TELEMETRY_OK"], decision="allow")`, exact marker argv | allow |
| Same rule, extra argument `EXTRA` | allow |
| Same rule, `printf OTHER` | no matching rule and no decision |
| Empty-prefix forbidden catch-all | rejected by parser |

These rules are prefixes, not an exact argv allowlist. Most-restrictive matching
also prevents treating a broad forbidden rule as an allow-exception mechanism.
The documented `allow` action permits outside-sandbox execution, so the trial rule
was evaluated only as a temporary rule file, never installed into active rules.
No unmatched-command result is interpreted as a denial. A finite command denylist
would not establish rejection of arbitrary commands or alternate tools.

Prior hook fail-open limitations and the actual sandbox's successful non-marker
command remain negative evidence. No supported control tested here establishes
the required exact model-facing boundary across all tools. This is a bounded
qualification failure, not a claim that every conceivable CLI configuration is
incapable. No custom execution adapter, replacement runtime or dynamic-tool proxy
was substituted to manufacture a passing telemetry result.

## Reproduction and combined checks

[qualify_probe_controls.py](../qualify_probe_controls.py) is an offline controller
check, not a launcher. Copy it into the already prepared disposable Linux worker
outside the empty workspace. As the unprivileged worker identity with its dedicated
home and a network namespace with no route, invoke:

```sh
python3 qualify_probe_controls.py --binary /opt/codex/bin/codex --workspace /work
```

The controller must supply the dedicated HOME/CODEX_HOME and process timeout;
never run this against a personal or study home. It changes only that home's skill
configuration, temporarily enables one skill for a positive control, then leaves
all discovered skills disabled. If interrupted, discard the qualification and
rerun offline before any inference. Its request allowlist contains only initialize,
skills/list and skills/config/write; no thread/turn, login, account or model calls.
Temporary rule files are removed. Final script exit was 0 and receipts included:

```json
{"skill_positive_control":true,"restart_enabled_skills":0,"disabled_catalog_entries":6,"model_context_verified":false}
{"empty_prefix_rejected":true,"marker_only_boundary_qualified":false,"inference_attempted":false}
```

After configuration changes, combined non-inference checks again produced the
fixed marker, denied synthetic credential/grader/prior-run reads and workspace
writes, found no host Windows mount or relay socket accessible to tools, and ran
inside a no-default-route namespace. Owning-context canary readability passed.
The static PID-namespace timeout returned 124 with no surviving test child.
Binary SHA-256 still equals
`3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022`.
Provider-route controls were not repeated or claimed live in this follow-up;
their prior scoped receipts remain historical. The guest was stopped again.

Remaining handoff is engineering review of the exact execution-boundary limitation,
not owner login. Actual session context exclusion, exact-tool rejection and fresh
combined authenticated isolation remain unverified. Do not consume the attempt
under the weaker prefix/hook controls. A different execution path would require
prospective review for telemetry validity, not silent substitution. Historical
proposal/checksum, preregistration and hard-disabled study launcher are unchanged.
