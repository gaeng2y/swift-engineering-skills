---
name: swift-observability
description: "Instrument Swift apps with privacy-aware Logger categories, signposts, MetricKit diagnostics, and actionable failure context."
---

# Swift Observability

## Start with a diagnostic question
Identify the user-visible failure and the stages needed to distinguish causes. Reuse the existing logging/analytics abstraction and privacy policy. Logging every callback is not a diagnosis.

## Instrumentation decisions
- Use stable subsystem/category names and structured fields. Carry a non-sensitive operation identifier across enqueue, start, completion, cancellation, and retry.
- Record elapsed durations with a monotonic clock. Wall-clock time is for correlating events, not measuring duration.
- Use signpost intervals around the actual operation lifetime, balancing endings on errors and cancellation as well as success.
- Keep credentials, access tokens, signed URLs, user text, and media out of logs. Treat privacy annotations as a backstop, not permission to emit secrets.
- Separate expected cancellation from failure. Preserve useful error domain/code and stage instead of reducing all errors to a generic message.
- Use MetricKit for aggregated production diagnostics where supported; do not expect immediate delivery or per-user event tracking.

## Validation
Reproduce success and one failure, then verify the emitted sequence identifies the failing stage without exposing sensitive data. Measure logging overhead on hot paths. Separate observed diagnostics from hypotheses when reporting an incident.

## Primary reference

[Swift Observability documentation](https://developer.apple.com/documentation/os/logging). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
