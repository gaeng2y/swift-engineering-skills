---
name: core-data
description: "Implement or debug Core Data context concurrency, fetch performance, migrations, persistent history, and CloudKit-backed stores."
---

# Core Data

## Follow the store lifecycle
Identify the NSPersistentContainer, model versions, loaded stores, context hierarchy, merge policy, and fetch consumers. Keep the existing model and storage technology unless migration is requested.

## Correctness boundaries
- Access managed objects on their context queue using perform APIs. Transfer NSManagedObjectID values between contexts and resolve them there; do not send live managed objects across queues.
- Obtain permanent identifiers when another context must resolve newly inserted objects, and ensure the insertion is saved to the shared store before resolving it.
- A child-context save only pushes changes to its parent. Trace saves through to the persistent store before reporting durable success.
- Batch updates/deletes bypass ordinary managed-object change tracking. Merge changed object IDs or refetch affected contexts so UI state is not stale.
- Prefer bounded fetches, predicates, batch sizes, and targeted relationship prefetching. Measure faults and query counts before adding caches.
- Keep shipped model versions. Check lightweight migration eligibility; use an explicit migration strategy when the model change requires it.

## Validation
Test old-store migration and reopening on disk, conflicting writes in two contexts, rollback after failure, and deletion visibility. Never use store deletion as an automatic recovery path. For NSPersistentCloudKitContainer, distinguish local save, export, import, and UI merge when diagnosing sync.

## Primary reference

[Core Data documentation](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/CoreData/Concurrency.html). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
