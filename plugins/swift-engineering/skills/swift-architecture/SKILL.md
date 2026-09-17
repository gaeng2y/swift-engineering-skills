---
name: swift-architecture
description: "Plan or refactor Swift feature boundaries, dependency ownership, navigation, and persistence choices without imposing a new architecture."
---

# Swift Architecture

## Establish the boundary
Read the feature entry point, state owner, side effects, and callers before proposing changes. Record the deployment target, Swift language mode, existing architecture, and requested behavior. A planning request produces a plan; it does not authorize implementation.

## Decisions
- Keep TCA in existing TCA features and ordinary Swift in features that already use it. State complexity alone does not justify adding a dependency.
- Put state at the narrowest owner that survives the required lifecycle. Distinguish view identity, screen lifetime, signed-in session, and persisted data.
- Inject a dependency where replacement or deterministic testing is needed; do not wrap every framework in a protocol.
- Preserve an existing persistence engine. Compare SQLite/GRDB, SwiftData, Core Data, and files against migration, synchronization, and query requirements for new storage.
- Trace navigation from external input through authentication to the selected screen. Retain pending routes while authentication completes, then revalidate access.
- For module extraction, first map imports, public API, resource ownership, and build target membership. Avoid circular dependencies and speculative modules.

## Deliver and verify
Name affected files, the state transition, failure behavior, and a migration path when data changes. Select one observable behavior for validation. For implementation, check cancellation and account changes at the actual side-effect boundary. Report tests run separately from proposed tests.

## Primary reference

[Swift Architecture documentation](https://www.swift.org/documentation/api-design-guidelines/). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
