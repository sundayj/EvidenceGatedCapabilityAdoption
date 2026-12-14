# Non-inference staging checkpoint

Started clean at `dbe42fae50ad4c8c87a87b615acc81ed61e01c54` on 2026-12-14.
The owner authorized one conditional 60-second non-study telemetry attempt.
**Attempt unused; not ready for login or inference.** No thread or turn started.

Rebuilt a disposable WSL2 guest from the previously pinned Ubuntu archive;
SHA-256 `e77b6f10c2590cef872b33ee9f635a0e3fd1f57fb074c0e52b5c7f56147a0c86`.
Verified npm SHA-512 integrity for the pinned Linux Codex package and installed
the bundled helpers. Actual worker CLI returned `codex-cli 0.154.0`; binary
SHA-256 `3188814c35471432d4123203e0eb38e5bddc60226e3d7ddf0e59e649ea140022`.
Host-drive automount and interop were disabled only in this guest. No existing
distribution or global setting was changed. The guest dependencies were installed
for qualification, not treated as a newly frozen study runtime.

Executed the retained credential-free provider-route probe through the actual
worker CLI. Two provider HTTPS checks returned CONNECT/HTTPS/TLS `200/200/0`;
six negative route controls were denied (403); direct provider egress failed.
The named tool sandbox denied the relay, synthetic credential, grader and prior-run
markers while permitting its positive workspace marker. Owning-context readability
of all synthetic markers was verified separately. No credential value was used.
The probe shut down its temporary relay processes on exit.

Tightened the tool profile to read-only workspace. Actual `codex sandbox` produced
`TELEMETRY_OK`, refused a workspace write and denied protected marker reads.
A separate static timeout/PID-namespace control terminated its child process:
timeout exit 124, no surviving child. Empty workspace and absence of session
directories were observed before metadata checks. This is a cleanup control,
not proof of cleanup for a future authenticated invocation.

Two important negative results prevent proceeding:

1. The same actual sandbox successfully printed `NON_MARKER_CANARY`. Filesystem
   and network confinement does **not** enforce the required exact marker-only
   command. CLI help and locally generated protocol schema were inspected without
   inference. Hooks are available, but [official hook documentation](https://developers.openai.com/codex/hooks)
   warns that errors/timeouts/malformed responses can permit tool execution.
   A hook-only allowlist therefore was not accepted as a fail-closed gate.
2. A fresh signed-out app-server passed initialize and account/read, but the
   attempted empty skills/list assertion failed. Diagnosis returned six bundled
   skills: imagegen, openai-docs, plugin-creator, review-agent, skill-creator,
   skill-installer, with no discovery errors. No EGCA or study skill was present.
   Fresh state alone must not be reported as a skills-free context.

No device login was initiated. No account freshness, reload state, included quota,
model effort/speed support, actual tool events or model token usage was qualified.
Prior sanitized billing observations remain historical, not dispatch evidence.
The disposable guest is retained stopped for further offline qualification; no
active route or login session is intentionally retained. Downloaded public runtime
artifacts and the credential-free staging inputs remain local and untracked.

Next engineering handoff: qualify an exact fail-closed tool execution gate at the
actual execution boundary, including malformed and alternate-tool negatives, and
explicitly disable/verify bundled skills for this probe. Then rerun the combined
boundary and timeout checks before presenting owner-mediated device login.
Do not ask the owner to log in to an incompletely qualified worker. After that
handoff, fresh pre/post billing and model/settings evidence are still required.
No smoke, pilot, model execution, purchase, manifest/preregistration change, push
or issue write occurred. The one authorized attempt remains available.
