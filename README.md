# Swift Engineering Skills

Shared [Agent Skills](https://agentskills.io/) for Codex CLI, Claude Code, and other compatible agents. The repository contains **37 skills** and **11 additional Claude Code agents**. One skill directory is shared by both plugin manifests and the npm-distributed Skills CLI.

## Install with npx

Requires Node.js compatible with the [Skills CLI](https://github.com/vercel-labs/skills) (the tested CLI 1.5.26 requires Node 22.20+).

```bash
# Run from the project where you want to use the skills.
npx skills add gaeng2y/swift-engineering-skills --agent codex

# Discover skills, select a subset, or install for both agents.
npx skills add gaeng2y/swift-engineering-skills --list
npx skills add gaeng2y/swift-engineering-skills --agent codex --skill swiftdata app-intents
npx skills add gaeng2y/swift-engineering-skills --agent codex claude-code

# Add --global for all your projects; omit it for project-local installation.
```

This uses the existing npm package `skills`, following [marketingskills](https://github.com/coreyhaines31/marketingskills). No separate npm package or custom installer is required. It installs skills, not Claude agents/hooks or a Codex marketplace registration. Choose either skills installation or plugin installation to avoid duplicate skill entries.

Before publishing repository changes, install from your local checkout instead:

```bash
npx skills add /path/to/swift-engineering-skills --agent codex
```

## Install as a plugin

### Codex CLI

Use a Codex CLI version that exposes `codex plugin --help`:

```bash
codex plugin marketplace add gaeng2y/swift-engineering-skills
codex plugin add swift-engineering@swift-engineering-skills
```

For an unpublished local checkout, replace the first command's source with the absolute repository path. Start a new Codex session after installation. Describe the task normally or select an installed skill with `$` completion, for example `$swiftdata` or `$urlsession-networking`.

### Claude Code

```text
/plugin marketplace add https://github.com/gaeng2y/swift-engineering-skills
/plugin install swift-engineering@claude-swift-engineering
```

Claude Code also supports the bundled agents and optional hooks. See the [plugin guide](plugins/swift-engineering/README.md) and [hook setup](plugins/swift-engineering/hooks-scripts/README.md).

## Compatibility

| Capability | Codex plugin | Claude plugin | npx skills |
|---|---|---|---|
| Shared SKILL.md instructions and bundled references/scripts | Yes | Yes | Yes |
| Claude agents, model routing, agent handoffs | No | Yes | No |
| Optional Claude hooks | No | Manual configuration | No |
| Apple documentation MCP server | Optional | Agent workflows may use Sosumi | Optional |

Skills do not require Claude-specific tools. Use available documentation tools, official documentation, and local SDK interfaces. Check the project's deployment target, language mode, and architecture; modern APIs do not imply permission to raise the target or replace its persistence framework.

## Skill catalog

| Skill | Area |
|---|---|
| [app-intents](plugins/swift-engineering/skills/app-intents/SKILL.md) | App Intents |
| [app-store-readiness](plugins/swift-engineering/skills/app-store-readiness/SKILL.md) | App Store Readiness |
| [apple-accessibility](plugins/swift-engineering/skills/apple-accessibility/SKILL.md) | Apple Accessibility |
| [apple-build-tools](plugins/swift-engineering/skills/apple-build-tools/SKILL.md) | Apple Build Tools |
| [apple-focus](plugins/swift-engineering/skills/apple-focus/SKILL.md) | Focus and Keyboard Navigation |
| [apple-media](plugins/swift-engineering/skills/apple-media/SKILL.md) | Apple Media |
| [apple-notifications](plugins/swift-engineering/skills/apple-notifications/SKILL.md) | Apple Notifications |
| [background-execution](plugins/swift-engineering/skills/background-execution/SKILL.md) | Background Execution |
| [cloudkit-sync](plugins/swift-engineering/skills/cloudkit-sync/SKILL.md) | CloudKit Synchronization |
| [composable-architecture](plugins/swift-engineering/skills/composable-architecture/SKILL.md) | The Composable Architecture (TCA) |
| [core-data](plugins/swift-engineering/skills/core-data/SKILL.md) | Core Data |
| [foundation-models](plugins/swift-engineering/skills/foundation-models/SKILL.md) | Foundation Models |
| [generating-swift-package-docs](plugins/swift-engineering/skills/generating-swift-package-docs/SKILL.md) | Swift Package Documentation Generator |
| [grdb](plugins/swift-engineering/skills/grdb/SKILL.md) | GRDB |
| [haptics](plugins/swift-engineering/skills/haptics/SKILL.md) | Haptics |
| [ios-26-platform](plugins/swift-engineering/skills/ios-26-platform/SKILL.md) | iOS 26 Platform |
| [ios-hig](plugins/swift-engineering/skills/ios-hig/SKILL.md) | iOS Human Interface Guidelines |
| [localization](plugins/swift-engineering/skills/localization/SKILL.md) | Localization |
| [modern-swift](plugins/swift-engineering/skills/modern-swift/SKILL.md) | Modern Swift (6.2+) |
| [sqlite-data](plugins/swift-engineering/skills/sqlite-data/SKILL.md) | SQLite Data |
| [storekit](plugins/swift-engineering/skills/storekit/SKILL.md) | StoreKit |
| [swift-architecture](plugins/swift-engineering/skills/swift-architecture/SKILL.md) | Swift Architecture |
| [swift-diagnostics](plugins/swift-engineering/skills/swift-diagnostics/SKILL.md) | Swift Diagnostics |
| [swift-formatting](plugins/swift-engineering/skills/swift-formatting/SKILL.md) | Formatting and Calendar Semantics |
| [swift-networking](plugins/swift-engineering/skills/swift-networking/SKILL.md) | Swift Networking |
| [swift-observability](plugins/swift-engineering/skills/swift-observability/SKILL.md) | Swift Observability |
| [swift-performance](plugins/swift-engineering/skills/swift-performance/SKILL.md) | Swift Performance |
| [swift-security](plugins/swift-engineering/skills/swift-security/SKILL.md) | Swift Security |
| [swift-style](plugins/swift-engineering/skills/swift-style/SKILL.md) | Swift Style Guide |
| [swift-testing](plugins/swift-engineering/skills/swift-testing/SKILL.md) | Swift Testing Framework |
| [swiftdata](plugins/swift-engineering/skills/swiftdata/SKILL.md) | SwiftData |
| [swiftui-advanced](plugins/swift-engineering/skills/swiftui-advanced/SKILL.md) | SwiftUI Advanced |
| [swiftui-patterns](plugins/swift-engineering/skills/swiftui-patterns/SKILL.md) | SwiftUI Patterns (iOS 17+) |
| [uikit-integration](plugins/swift-engineering/skills/uikit-integration/SKILL.md) | UIKit Integration |
| [urlsession-networking](plugins/swift-engineering/skills/urlsession-networking/SKILL.md) | URLSession HTTP Networking |
| [widgets-live-activities](plugins/swift-engineering/skills/widgets-live-activities/SKILL.md) | Widgets and Live Activities |
| [xctest-ui-testing](plugins/swift-engineering/skills/xctest-ui-testing/SKILL.md) | XCTest UI and Performance Testing |

The existing SwiftUI/concurrency/TCA skills remain the detailed guides for those areas. New skills cover persistence, architecture, accessibility, App Intents, widgets and Live Activities, background work, observability, security, performance, UIKit, UI testing, build tooling, HTTP, media, CloudKit, notifications, focus, releases, and formatting.

## Development

```text
.agents/plugins/marketplace.json              Codex marketplace
.claude-plugin/marketplace.json               Claude marketplace
plugins/swift-engineering/
  .codex-plugin/plugin.json                   Codex manifest
  .claude-plugin/plugin.json                  Claude manifest
  skills/<name>/SKILL.md                      Shared skill source
  agents/                                    Claude-specific agents
scripts/validate.py                          Distribution checks
```

Keep new skills self-contained and name their activation boundary in the description. Use relative paths for bundled references. Do not copy third-party skill text without preserving its license and attribution. See [source review](docs/source-review.md) for the expansion rationale and reference repositories.

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate.py
python3 -m unittest discover -s tests
npx skills add . --list
```

The checks validate metadata, references, and packaging consistency; they do not prove runtime Swift behavior or model quality. For changes that warrant a release, use the existing version helper:

```bash
bash plugins/swift-engineering/scripts/bump-plugin-version.sh minor
```

This updates both plugin versions, the Claude marketplace version, and the plugin README. Publishing, pushing, and installing into your personal agent configuration are separate actions.

## License and credits

MIT. Original toolkit by John Rogers; see [LICENSE](LICENSE). The additional guidance is original text informed by public topic indexes and primary documentation, not a vendored copy of community skills.
