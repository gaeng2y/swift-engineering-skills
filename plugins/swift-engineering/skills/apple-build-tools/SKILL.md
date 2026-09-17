---
name: apple-build-tools
description: "Diagnose or configure Xcode, Swift Package Manager, simulator selection, signing, and CI build/test commands."
---

# Apple Build Tools

## Read configuration first
Identify the workspace/project, scheme, target dependencies, resolved packages, Xcode selection, and supported destinations. Read repository build instructions before choosing a command. For generated projects, edit the generator's source rather than generated project files.

## Reproducible commands
- Discover schemes and destinations instead of inventing them. Keep code signing enabled for device/archive operations; disable it only for a suitable local validation job.
- Reuse the default build cache and DerivedData unless project instructions specify otherwise. Do not introduce a temporary -derivedDataPath or --scratch-path merely to avoid a lock.
- If build.db is locked, wait for the owning build. Do not kill unrelated builds or remove database journals.
- Preserve Package.resolved and existing dependency constraints. A package update is not a generic fix for every build failure.
- Diagnose the first actionable build error and its dependency context. Avoid clearing every cache before collecting evidence.
- Choose an available simulator by identifier and confirm its OS/runtime supports the target. Do not erase devices or revoke signing assets as routine troubleshooting.

## Validation
Record the exact command, destination, exit status, and first relevant failure. Preserve logs/xcresult in the repository's approved output location. Distinguish parsing, package resolution, compilation, test execution, archive creation, and upload; success at one does not prove the next.

## Primary reference

[Apple Build Tools documentation](https://www.swift.org/documentation/package-manager/). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
