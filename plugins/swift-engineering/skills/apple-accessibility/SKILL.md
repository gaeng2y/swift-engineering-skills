---
name: apple-accessibility
description: "Audit or fix VoiceOver, Dynamic Type, keyboard access, reduced motion, and accessibility semantics in SwiftUI or UIKit screens."
---

# Apple Accessibility

## Audit a complete interaction
Choose the user journey and inspect its visual hierarchy, accessibility tree, focus order, and state changes. Confirm platforms and supported input methods before choosing modifiers.

## Decisions that prevent regressions
- Prefer native Button, Toggle, and navigation controls to gesture-only text or images. Preserve the native role and activation behavior.
- Give controls meaningful labels and values. Use hints for consequences that are not evident; do not repeat the role in the label.
- Group decorative content when it forms one meaningful element, but keep separately actionable children reachable. Hiding a container can hide all controls inside it.
- Let text scale and layouts reflow. Test the largest accessibility sizes; avoid fixing clipping by shrinking fonts or removing essential information.
- Use more than color to express status and preserve contrast in light/dark and increased-contrast appearances.
- Respect Reduce Motion without removing essential state feedback. Move accessibility focus after a meaningful transition, not on every render.
- For custom UIKit drawing, expose semantic elements and usable activation frames. Do not replace a human-facing label with a test identifier.

## Validation
Exercise the journey with VoiceOver and keyboard where supported, including loading, errors, dismissal, and return focus. Use Accessibility Inspector for additional findings. Static modifiers and automated audits are evidence, not proof that the whole journey is accessible.

## Primary reference

[Apple Accessibility documentation](https://developer.apple.com/accessibility/). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
