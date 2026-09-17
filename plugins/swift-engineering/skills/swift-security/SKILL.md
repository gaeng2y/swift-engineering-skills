---
name: swift-security
description: "Review or implement Keychain storage, authentication boundaries, secure networking, file protection, and privacy-sensitive Swift code."
---

# Swift Security

## Identify the boundary
Trace untrusted input and sensitive data from entry to storage, logs, network, and output. State the concrete threat and the affected account/resource before changing code.

## Decisions
- Store secrets in Keychain, not UserDefaults or bundled configuration. Choose the most restrictive accessibility class compatible with actual background and device-migration requirements.
- Handle duplicate items, missing items, and locked-device errors explicitly. Avoid broad deletion queries; scope updates and logout cleanup to the intended account/service.
- Keep server authorization authoritative. A hidden UI or successful biometric prompt does not authorize access to a server resource.
- Validate URL schemes, hosts, identifiers, and file paths at entry points. Recheck access after authentication or account switching; reject traversal outside an intended container.
- Preserve TLS validation and ATS. Do not bypass certificate errors to fix connectivity. If pinning already exists, account for certificate/key rotation before changing it.
- Use platform cryptography rather than custom algorithms. Do not log tokens, keys, signed URLs, or personal content.

## Validation
Test denied access, malformed input, account switching, unavailable Keychain items, and narrow cleanup. Report exploit conditions and evidence. Do not call a static review a penetration test or a compliance certification.

## Primary reference

[Swift Security documentation](https://developer.apple.com/documentation/security/restricting-keychain-item-accessibility). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
