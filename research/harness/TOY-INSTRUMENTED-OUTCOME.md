# Consumed instrumented toy outcome

Executed build: `42f6bd428b45e202b7c58e017340a52c6ccea6ff`.
Source of live facts: coordinator's sanitized report; no raw capture or provider
data was read during this offline review. Both attempts remain consumed. No
retry, reservation reset, new authorization, study run or live code change.

The coordinator independently checked the build, staging binding and 33 tests,
and fresh matched personal Usage/native observations: 99% remaining, zero credits,
reload off. Exactly one authorized attempt returned exit 2, consumed_no_retry,
timeout false, with no outcome file. The journal reported native started, thread
flushed and acknowledged, turn write intent and flushed, then refusal reason
write_ambiguous before turn acknowledgment. Client and outer cleanup completed;
relay socket/listener were absent and the guest was terminated. Post observations
still showed 99% remaining, zero credits, reload off and no recorded credit usage.
These observations do not establish whether inference occurred or whether a
provider admitted the request.

## Offline finding

The exact code marks turn_flushed after writing and flushing the local pipe, not
after provider admission. It marks turn_acknowledged only after the framed reader
returns a matching result and a nonempty string turn ID is extracted. Therefore
an EOF, malformed frame, error response, unexpected notification/server request,
wrong response ID, or invalid result shape can all fail in the observed interval.
Even a received acknowledgment followed by a journal write failure cannot be
excluded from these labels alone.

The response reader accepts exact id/result envelopes and a narrow notification
allowlist before turn acknowledgment. Error envelopes are refused, without a
separate durable classification. This is a concrete diagnostic limitation, not
proof of a native schema mismatch. Three offline fake-frame cases (EOF, synthetic
error response, unallowed notification) each reproduced turn_flushed, no recorded
turn_acknowledged, write_ambiguous, and exactly one turn submission. None replayed.
The existing 33 focused toy tests also passed. No live entry or parser was changed.

Previously recorded pinned 0.154.0 schema-review notes describe the native request
fields and combined-output semantics. The inspected host-local locations did not
contain an exported schema suitable for independently checking further optional
response fields or notification ordering. The stopped guest was not opened to
retrieve it. No exact maintainable protocol discrepancy or root cause is proven.
The existing synthetic positive fixtures only prove acceptance of their known
shape, not exhaustive compatibility with every native notification order.

Simplest next step, if separately requested: compare an already sanitized/exported
pinned schema with the reader, and design a bounded whitelist of refusal categories
(error envelope, EOF, unsupported frame, result shape, journal failure) in fake
frames. Do not relax the allowlist speculatively or run another live attempt to
obtain missing evidence. This review does not authorize implementation or a probe.
