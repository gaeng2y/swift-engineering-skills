---
name: cloudkit-sync
description: "Implement or diagnose direct CloudKit synchronization, record conflicts, account changes, sharing, and offline recovery."
---

# CloudKit Synchronization

## Map ownership and progress
Identify container, environment, database scope, zones, record identifiers, local store, and synchronization engine. Preserve the project's existing CKSyncEngine or custom pipeline rather than adding a competing sync loop.

## Sync invariants
- Local persistence and remote synchronization are separate outcomes. Keep pending changes durable across process termination.
- Model deletes/tombstones and conflicts explicitly; avoid last-writer-wins unless it matches the product's data semantics.
- Inspect per-record errors in partial failures. Retry transient failures with server guidance; do not retry permission/schema failures forever.
- Advance change tokens/checkpoints only after applying the associated changes successfully. If a token expires, rebuild the appropriate scope without deleting unsynced local edits.
- Handle iCloud sign-out/account changes and unavailable accounts. Prevent one account's pending writes or cached private data from leaking into another account.
- Push notifications signal that changes may exist; they are not a complete or guaranteed change log.
- Verify production schema deployment and entitlements separately from development-environment success.

## Validation
Use two clients to exercise offline edits, conflicting changes, deletion, partial failures, and relaunch. Test sharing/permissions in the intended database scope. Unit tests can validate merge policy; actual CloudKit delivery and account behavior require integration validation.

## Primary reference

[CloudKit Synchronization documentation](https://developer.apple.com/documentation/cloudkit). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
