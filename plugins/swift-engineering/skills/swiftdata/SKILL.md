---
name: swiftdata
description: "Implement or diagnose SwiftData models, queries, ModelContext isolation, schema migrations, and persistence tests in projects using SwiftData."
---

# SwiftData

## Inspect before changing storage
Read the model schema, ModelContainer configuration, context owners, deployment target, and any CloudKit configuration. Preserve existing stores; do not delete user data to make a migration pass.

## Implementation decisions
- Treat context-bound models as local to their isolation domain. Pass stable identifiers or value snapshots across actors; fetch in the destination context.
- Use the UI context for UI work and an appropriate ModelActor for isolated background persistence. Making a method async does not automatically move its work off the main actor.
- Use explicit save/error handling for operations whose success is shown to users. Autosave is not a transaction-completion signal.
- Bound fetches and sort deterministically. Avoid fetching a complete store just to count or display one page.
- Specify relationship ownership and delete rules deliberately. Check inverse relationships and CloudKit schema constraints before enabling sync.
- For a schema change, inspect VersionedSchema and SchemaMigrationPlan requirements against the supported OS. Keep released schema definitions stable.

## Validation
Use an in-memory container for model behavior, but an on-disk fixture from the previous schema for migration and reopen tests. Verify failed saves, deletion rules, empty results, and restart persistence. Test CloudKit separately on a configured device/account; an in-memory test does not validate synchronization.

## Primary reference

[SwiftData documentation](https://developer.apple.com/documentation/swiftdata/modelcontext). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
