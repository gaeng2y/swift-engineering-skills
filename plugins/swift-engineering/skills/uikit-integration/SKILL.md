---
name: uikit-integration
description: "Implement UIKit screens, collection/table view behavior, or SwiftUI interoperability using representables and hosting controllers."
---

# UIKit Integration

## Preserve lifecycle ownership
Read the view/controller lifecycle, data source, delegate, and containing navigation structure. Keep working UIKit code; a SwiftUI migration is a separate decision.

## Implementation boundaries
- Perform UIKit mutations on the main actor. Keep model loading and expensive transformations outside repeated layout/configuration paths.
- For reusable cells, reset transient state and cancel prior work on reuse. Match async results to a stable item identifier before applying them.
- Use stable identifiers for diffable data sources and update model state consistently with snapshots. Do not identify an async result by an old index path.
- Establish constraints once where possible. Respect safe areas, content size categories, intrinsic size, and containment rather than hard-coding screen dimensions.
- In UIViewRepresentable or UIViewControllerRepresentable, create once in make, reconcile state in update, and release observers/tasks in dismantle. A coordinator bridges callbacks; it must not create update feedback loops.
- For hosted SwiftUI, maintain proper parent/child controller containment and decide who owns navigation and sizing.

## Validation
Exercise scrolling reuse, delayed completion, rotation/resizing, Dynamic Type, repeated presentation/dismissal, and deallocation. Verify both directions of state updates at SwiftUI/UIKit boundaries.

## Primary reference

[UIKit Integration documentation](https://developer.apple.com/documentation/swiftui/uiviewrepresentable). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
