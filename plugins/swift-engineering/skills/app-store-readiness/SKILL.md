---
name: app-store-readiness
description: "Prepare Apple app release validation, privacy disclosures, review notes, and evidence-based release notes without publishing automatically."
---

# App Store Readiness

## Establish the release scope
Read the actual version/build, commit range, supported devices, entitlements, privacy manifest, and requested distribution channel. Inspect current Apple guidance before making claims about review requirements.

## Prepare reviewable artifacts
- Derive release notes from user-visible changes in the selected diff. Separate internal refactoring from product changes and do not invent performance claims.
- Reconcile privacy disclosures with collected data, third-party SDK behavior, tracking, and required-reason API usage. A generated manifest alone does not establish correctness.
- Check usage descriptions and permission flows on supported devices. Match screenshots and metadata to the submitted build and current product behavior.
- Verify account/login, purchase/restore, subscription management, and data deletion flows where the app offers them. Put necessary reviewer access instructions in the designated secure channel.
- Check signing, capabilities, version/build uniqueness, and archive validation using existing project tooling. Do not expose signing credentials in logs or documentation.
- Produce draft metadata/review notes first. Upload, submit, or release only within the user's explicit authorization for that operation.

## Validation
Report archive validation, device journeys, purchase sandbox tests, and metadata checks separately. Mark untested cases and unresolved review dependencies. Passing local checks cannot guarantee App Review acceptance.

## Primary reference

[App Store Readiness documentation](https://developer.apple.com/app-store/review/guidelines/). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
