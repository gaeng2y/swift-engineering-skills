---
name: urlsession-networking
description: "Implement or debug HTTP APIs, URLSession downloads/uploads, authentication refresh, cancellation, retries, and HTTP caching."
---

# URLSession HTTP Networking

## Trace one request end to end
Read request construction, authentication, URLSession configuration, status handling, decoding, cancellation, and consumers. Use Network.framework skills for lower-level sockets; this skill covers HTTP application behavior.

## Correctness decisions
- Build URLs using URLComponents and validate schemes/hosts at trust boundaries. Do not concatenate unescaped query values.
- Check HTTP status before decoding a success model. Keep transport, server, decoding, and cancellation errors distinguishable without exposing credentials in diagnostics.
- Propagate cancellation to the underlying task and avoid retrying cancellation. Bound concurrency for batches and large transfers.
- Retry only operations whose semantics allow it, with bounded attempts/backoff. Use a server-supported idempotency key for retryable writes where applicable.
- Coordinate token refresh so concurrent failures do not launch an uncontrolled refresh storm. Scope credentials and in-flight work to the account; discard obsolete results after logout/account change.
- Treat signed URLs as expiring credentials. Obtain a new one through the authorized flow when required; do not endlessly retry an expired URL.
- Stream or download large responses to files. Use appropriate cache policy and HTTP validators rather than an unbounded custom cache.

## Validation
Test non-2xx responses, malformed payloads, cancellation, timeout, offline recovery, duplicate retries, and account changes using controlled URLProtocol or server fixtures. Validate background transfers separately with their delegate/relaunch lifecycle.

## Primary reference

[URLSession HTTP Networking documentation](https://developer.apple.com/documentation/foundation/urlsession). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
