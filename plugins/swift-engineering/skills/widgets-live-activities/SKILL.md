---
name: widgets-live-activities
description: "Build or debug WidgetKit timelines, configurable or interactive widgets, and ActivityKit Live Activities."
---

# Widgets and Live Activities

## Choose the update model
Use WidgetKit timelines for glanceable content; use ActivityKit for an ongoing activity with a defined end. Check each API against the extension deployment target. A Live Activity is not a continuously executing app.

## Widgets
- Supply lightweight placeholder and snapshot content; do not make the gallery depend on a network request.
- Produce timeline entries from persisted snapshots. App memory and extension memory are separate; use a correctly entitled shared container when needed.
- Reload requests are budgeted hints, not exact timers. Show meaningful stale/offline content and a last-update indication when freshness matters.
- Use AppIntentConfiguration for supported configurable widgets and App Intents for supported buttons/toggles. Persist changes before asking for a refresh.
- Validate deep links and account access again when the containing app opens.

## Live Activities
Keep immutable attributes separate from changing content state. Handle authorization being disabled, stale data, completion, and dismissal. Observe push-token updates when using remote updates; do not treat the first token as permanent. Keep secrets out of Lock Screen content and payloads.

## Validation
Preview supported families and appearances, then test extension execution, locked-device presentation, account changes, offline state, and activity ending on a device. A SwiftUI preview does not validate timeline scheduling or push delivery.

## Primary reference

[Widgets and Live Activities documentation](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
