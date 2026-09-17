---
name: apple-focus
description: "Fix SwiftUI FocusState, keyboard focus, accessibility focus, and tvOS focus-engine navigation across dynamic content."
---

# Focus and Keyboard Navigation

## Identify the focus system
Distinguish text input focus, keyboard/focus-engine selection, and VoiceOver accessibility focus. They solve different problems; moving one does not guarantee the others follow.

## Stable focus behavior
- Represent form focus with stable semantic cases or item identifiers. Do not bind multiple simultaneously visible fields to an indistinguishable focus value.
- Move focus after the destination exists in the view hierarchy. Avoid timing guesses using arbitrary delayed dispatch.
- Preserve focus while editing or diffing lists. If the focused item is removed, choose a nearby valid destination rather than leaving an unreachable state.
- Restore focus to the invoking control after dismissing a modal when appropriate. Avoid forcing focus on every body update or data refresh.
- Keep submit/next/done behavior aligned with form validation; explain an error before moving focus to the invalid field.
- On tvOS or keyboard-driven layouts, inspect focusable regions and directional movement. Use focus sections/guides only for an observed navigation problem.
- Accessibility focus changes should accompany meaningful context changes, not interrupt the person's reading continuously.

## Validation
Test initial presentation, modal dismissal, item deletion, validation failure, hardware keyboard navigation, and VoiceOver separately. A visible insertion caret does not prove accessibility focus is correct.

## Primary reference

[Focus and Keyboard Navigation documentation](https://developer.apple.com/documentation/swiftui/focusstate). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
