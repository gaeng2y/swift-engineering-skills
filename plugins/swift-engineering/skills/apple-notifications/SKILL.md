---
name: apple-notifications
description: "Implement local or remote notifications, APNs token handling, notification extensions, and validated notification deep links."
---

# Apple Notifications

## Trace delivery to destination
Identify notification authorization, token registration, backend association, payload, foreground handling, and tap routing. Receiving a device token is not proof that notification authorization was granted.

## Implementation decisions
- Request authorization in the relevant user flow, inspect current settings, and handle denial without repeated prompts.
- Treat APNs tokens as opaque and changeable. Update the backend association on registration and account changes; do not log tokens.
- Separate alert presentation, background processing, and navigation. Silent pushes are opportunistic and must not be the only recovery mechanism for critical state.
- Treat payloads and URLs as untrusted input. Resolve identifiers and current authorization before opening content, including cold launch and signed-out states.
- Keep foreground presentation choices explicit so the app does not duplicate its own in-app feedback.
- For notification service extensions, preserve a fallback content result and handle the expiration path. Bound attachment downloads and use extension-accessible storage.
- Avoid putting sensitive content on the lock screen unless the product's privacy requirements allow it.

## Validation
Cover denied/provisional/authorized states where supported, foreground/background/cold-start taps, missing records, account switching, and extension expiration. Simulator payload injection checks handling only; verify real APNs delivery with the proper environment separately.

## Primary reference

[Apple Notifications documentation](https://developer.apple.com/documentation/usernotifications). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
