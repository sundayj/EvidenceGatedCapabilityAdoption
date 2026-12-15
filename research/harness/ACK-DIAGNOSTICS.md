# Future-only acknowledgment diagnostics

No live path imports this helper. No accepted-frame allowlist, guard, reservation,
staged file or treatment is changed. Both attempts remain consumed. Nothing was
published or executed in the guest during this review.

`ack_diagnostics.py` reuses the unchanged strict response reader and reports only
local_eof, rpc_error, unexpected_notification, unexpected_envelope,
invalid_result_shape or journal_failure. Error values, method names, identifiers,
paths and messages are not retained in its receipt. The caller must still clean
up. A journal failure is a typed failure outside the journal: it cannot be assumed
that a failing journal durably records its own failure. No category proves provider
admission, inference or non-inference. The helper is not wired into dispatch.

Fake tests cover both thread and turn success shapes, EOF, RPC error, unknown
notification, malformed JSON, wrong response ID, invalid result shape and failed
journal operation. Existing toy tests verify unchanged guard behavior. No real
request or reservation is involved.

## Schema-source limitation

The retained Linux archive SHA-256 was independently recomputed as
`e27c83a49e6031685ee7f956c12aad5f16484d3a80181dd3fea930fb96b3832b`, matching
the prior pinned package receipt. Its member inventory contains no schema files.
The inspected host-local export names yielded no pinned schema. Installed host
npm package metadata reports version 0.154.0, but this alone does not verify the
Windows executable as the matching pinned Linux build. No binary was run and no
schema/codegen output was substituted. The verified Linux executable cannot be
run on this Windows host without the prohibited guest startup.

Consequently no new independent comparison of native thread/start or turn/start
result/error/notification schemas is claimed. The reviewed reader expects exact
id/result envelopes and nested thread.id or turn.id, rejects error envelopes,
and permits only its explicit notifications. Fake order tests do not prove native
notification order. No verified schema ordering constraint is available here;
no causal explanation for either consumed attempt follows from these tests.

Reproduce offline from repository root:

```powershell
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_ack_diagnostics.py
.harness-local/venv/Scripts/python.exe -m unittest discover -s research/harness -p test_toy*.py
```

Next review input: a provenance-bound export from the pinned binary, supplied
without another live attempt. Any integration of these diagnostics is separate
future work and must preserve ambiguity and cleanup when journal writes fail.
