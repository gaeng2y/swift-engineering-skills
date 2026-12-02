# Source review and coverage

Review date: 2026-09-17. Release 0.2.0 keeps the original 17 skills and adds 20 focused skills. New skill text is original; community repositories were used to identify missing topics, not copied wholesale. This page records the expansion's sources and scope; use the [README](../README.md) for installation and removal.

## References reviewed

- [gaeng2y/Swift-Agent-Skills](https://github.com/gaeng2y/Swift-Agent-Skills): its README is a topic index, not a bundle of skill implementations. Reviewed README blob `a9ed5f456e8c8c1c7ebdb5cd913cfee19e10fa09` through the GitHub connector. Its categories exposed gaps in persistence, accessibility, App Intents, background execution, focus, observability, security, and widgets.
- [twostraws/Swift-Agent-Skills](https://github.com/twostraws/Swift-Agent-Skills): public counterpart used while the supplied fork was unavailable through web retrieval.
- [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill): reviewed installation and design guidance in the README. Existing SwiftUI skills already cover this area, so a second overlapping SwiftUI skill was not imported.
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills): reviewed its shared Agent Skills format and `npx skills add` installation. It does not require this repository to publish its own npm installer.
- [vercel-labs/skills](https://github.com/vercel-labs/skills): reviewed discovery and agent selection; exercised the locally cached npm CLI version 1.5.26 against this repository and an isolated installation directory.

The index links are not endorsements or blanket license grants for their linked repositories. Future imports must inspect the actual source and license, preserve required notices, and record an upstream revision. This change does not vendor those implementations.

## Coverage decisions

| Area | Shared skill route |
|---|---|
| SwiftUI, concurrency, TCA, Swift Testing | Existing `swiftui-patterns`, `swiftui-advanced`, `modern-swift`, `composable-architecture`, `swift-testing` |
| Persistence | Existing SQLite/GRDB; new `swiftdata`, `core-data`, `cloudkit-sync` |
| Architecture and language | New `swift-architecture`, `swift-formatting`; existing `swift-style` |
| Accessibility and focus | New `apple-accessibility`, `apple-focus`; existing HIG/localization |
| System integrations | New `app-intents`, `widgets-live-activities`, `background-execution`, `apple-notifications` |
| Diagnostics and quality | New `swift-observability`, `swift-performance`, `swift-security`, `xctest-ui-testing` |
| App implementation and delivery | New `uikit-integration`, `urlsession-networking`, `apple-media`, `apple-build-tools`, `app-store-readiness` |

Each added skill has a specific trigger, task-specific decisions, failure cases, validation guidance, and a primary documentation link. Newer APIs still require SDK/deployment-target verification at use time. The skills are guidance, not tested implementations of every framework.

## Targeted corrections

- Quote the Swift Testing description so YAML does not interpret `#expect` as the start of a comment and truncate discovery metadata.
- Keep XCTest for UI/performance and existing suites. [Apple's testing guidance](https://developer.apple.com/documentation/xcode/adding-tests-to-your-xcode-project) distinguishes these from Swift Testing unit/integration tests.
- Remove the claim that compilation proves absence of all races; unsafe boundaries and logical races remain relevant.
- Replace unconditional weak captures, blanket main-actor tests, and eager reference loading with ownership, isolation, and task-specific decisions.
- Preserve existing persistence engines rather than treating SwiftData and Core Data as prohibited.

## Installation and validation boundaries

Release 0.3.0 organizes the same 37 skills into six domain plugins while preserving the Codex and Claude marketplace names. Each plugin has its own manifests and version; skill contents are unchanged by this reorganization. Shared skills do not translate Claude's agent model selection, handoffs, or hooks into Codex configuration. The npx route installs skill folders and bundled resources, not a plugin registration. Claude hooks require separate manual setup and removal.

Repository checks cover frontmatter, names, descriptions, local resource portability, catalog consistency, and distribution version alignment. The regression test deliberately breaks a reference, description, and skill path to check failure detection. CI also installs all skills into temporary Codex and Claude projects, installs each domain separately for Codex, and compares bundled file contents.

The README pins examples to the tested Skills CLI 1.5.26. Project installation is relative to the current directory, with a `skills-lock.json` record; global installation uses a separate record. A project install run from the home directory can occupy the same shared skills directory as a global install. Removal must use the original scope.

The full-bundle removal example names the current catalog’s 43 skills explicitly. It removes those names across agents in the selected scope, without selecting unrelated skill names. Keep that list aligned with the catalog when changing the bundle.

Remote GitHub installation uses pushed repository contents. Local-checkout installation is available before publishing; no npm publish is needed. No live Swift app, device, or model-behavior evaluation is implied by packaging checks.

## Poteto workflow

The maintainer’s five Babyfolio workflows (work, grill, TDD, proof, and simulator verification) inform the six Korean Poteto skills. The final diff review is also available on its own. The simulator guide uses a project-owned feature map so each app supplies its own schemes, routes, accessibility identifiers, and test accounts.
