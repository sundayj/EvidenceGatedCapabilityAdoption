# Early hook observation: blocked boundary qualification

Status: source-supported event, no qualified private receipt path in the existing
isolated runtime. No hook installed, trusted, configured or executed; no turn,
guest startup, app-server session or consumed-attempt access. No candidate claims
runtime readiness. This is a documentation-only negative result.

## Released source evidence

All references below are in official openai/codex tag `rust-v0.154.0`; these are
release source facts, not a byte-level attestation of installed runtime behavior.

- `codex-rs/core/src/hook_runtime.rs`, blob
  `e17f1508e7ffdb313af4c444d36dc4248e4d680b`, inspect_pending_input around
  lines 661–687 builds UserPromptSubmitRequest for TurnInput::UserInput and runs
  preview_user_prompt_submit/run_user_prompt_submit. It supplies session_id,
  turn_id, cwd, transcript_path, model, permission mode and the prompt.
- `codex-rs/hooks/schema/generated/user-prompt-submit.command.input.schema.json`,
  blob `6a10a9f75c19720b0863d11d7d7d80f190e8eacd`, requires the prompt and
  sensitive context/path fields as well as session_id and turn_id. A hook would
  necessarily receive these even if its receipt discarded them.
- `codex-rs/hooks/src/engine/command_runner.rs`, blob
  `b68474f0cfa9c4e5a208bfd0de4ae9fddd5821b6`, creates a child with piped stdin,
  stdout and stderr, sets kill_on_drop, and writes serialized hook input to stdin.
- `codex-rs/app-server/tests/suite/v2/hooks_list.rs`, blob
  `60ee539ad36904e30ec63e4d43f8b524879c3737`, exposes listing with enabled/current
  hash/trust status. Tests around lines 392–417 trust specific current hashes via
  hooks.state/config batch write before turns. Untrusted listing is not execution
  approval; bypass_hook_trust examples are explicitly unsuitable here.

Canonical reference prefix:
https://github.com/openai/codex/blob/rust-v0.154.0/

Coordinator's independent source review additionally reports core turn.rs invokes
inspection before input acceptance/persistence and cancellation branches can invoke
it; RegularTask emits TurnStarted before startup prewarm resolves. Those findings
were supplied by the coordinator, not independently re-extracted in this pass.
Therefore name any future receipt **local prompt observed**. It cannot establish
acceptance by all hooks, successful RPC acknowledgment, provider admission, inference
or billing. No receipt remains unknown (missing/untrusted hook, cancellation,
malformed input, disconnected client, write failure and no submission are distinct
possibilities). RPC response and hook receipt are different local milestones, not
independent provider proof. Schema does not establish their wire ordering.

## Concrete existing-boundary blocker

The reviewed toy_dispatch.py starts the native app-server with close_fds=True
(line 255 at 1189bb7). Root opens journal fd 4 for the reduced-UID controller worker,
which validates and uses it, but that capability is deliberately not inherited by
the native client or its hook children. Controller paths are root-private. A fixed
silent hook cannot write that journal through either existing route. Passing fd 4
to Codex, exposing a writable controller path, changing trust or introducing a new
channel would alter the reviewed security boundary. None was done.

The existing journal accepts only its enumerated phases/reasons and monotonic time;
it has no hook fingerprint fields. Quiet hook stdout does not mean invisible hook
lifecycle events or absence of subject effects. Trust/config discovery alone cannot
qualify receipt delivery or noninterference. hooks/list is a possible future
read-only discovery step, but extending frozen senders or starting an unnecessary
session cannot resolve the missing receipt capability and was not attempted.

## Verification scope and stop

Read-only inspection confirmed the close_fds boundary and journal descriptor use
on clean research HEAD 1189bb7. No hook implementation was added because the required
existing receipt path is unavailable without changing that boundary. Accordingly,
synthetic payload/rejection/duplicate/disconnect tests and no-turn runtime preflight
were NOT run; claiming them would qualify a hypothetical channel rather than this
runtime. Existing diagnostics and guards remain byte-identical. Both consumed
attempts and their artifacts remain untouched and unread.

A future design must first identify a separately reviewed private receipt channel
that does not expose journal authority to the subject, plus exact-hash hook trust
and subject-visibility policy. Only then test bounded input parsing, allowlisted
fingerprints/time, atomic duplicate handling, missing hook, client disconnect and
journal failure with fake inputs. Proving actual UserPromptSubmit execution requires
a turn and potentially trust approval, so it is beyond this offline qualification.
No rerun or authorization follows from this note.
