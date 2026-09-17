# Swift Engineering Skills

**37 Swift and Apple platform skills** for Codex CLI, Claude Code, and other [Agent Skills](https://agentskills.io/)-compatible tools. The Claude plugin also includes **11 specialized agents**. Both plugins and the Skills CLI use the same skill folders.

[Install](#install-with-npx) · [Update](#update-skills) · [Uninstall](#uninstall-skills) · [Plugin installation](#install-as-a-plugin) · [Skill catalog](#skill-catalog) · [Contributing](#development)

## Install with npx

The examples use the tested [Skills CLI](https://github.com/vercel-labs/skills) version **1.5.26**, which requires **Node.js 22.20+**. No separate npm package or custom installer is needed for this repository.

### In one project

Open the Swift project where you want to use the skills, then run:

```bash
cd /path/to/your-swift-project
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills \
  --agent codex --skill '*' --yes
```

This installs all 37 skills into that project's `.agents/skills/` and records them in `skills-lock.json`. The working directory determines the installation location; it does not have to be this repository.

**Do not run the project command from your home directory unless that is intentional.** Running it from `~` writes to `~/.agents/skills/`, which Codex also reads across projects, but keeps a project installation record at `~/skills-lock.json`. To remove that installation, run the project removal command from `~`, without `--global`.

### Across all projects

Use `--global` explicitly:

```bash
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills \
  --agent codex --skill '*' --global --yes
```

For Codex, CLI 1.5.26 stores these skills in `~/.agents/skills/` and the global installation record in `~/.agents/.skill-lock.json`. Avoid mixing a home-directory project install with a global install of the same skills.

### Select skills or agents

```bash
# Inspect the available skills without installing.
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills --list

# Install only the skills you need in the current project.
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills \
  --agent codex --skill swiftdata app-intents --yes

# Install the bundle for both Codex and Claude Code.
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills \
  --agent codex claude-code --skill '*' --yes
```

For a local checkout, replace `gaeng2y/swift-engineering-skills` with its absolute path. Still run the command from the destination project. Local installation works before changes are pushed to GitHub.

### Verify and use

```bash
# Project installation: run from the directory used during installation.
npx --yes skills@1.5.26 list --agent codex

# Global installation.
npx --yes skills@1.5.26 list --agent codex --global
```

Start a new Codex session in your Swift project and try:

```text
$swiftdata Review the existing model and persistence boundaries. Do not change code yet.
```

You can also describe the task normally and let the agent select a relevant skill. See [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) for supported locations and [the Claude plugin guide](plugins/swift-engineering/README.md) for its additional agents.

## Update skills

Rerun the same `add` command with the same source, skill selection, agent selection, and scope. Keep `--global` if that was how you installed. Review any local edits to installed skills before replacing them; maintain changes in the source checkout when possible.

## Uninstall skills

Use the same scope as the original installation: run from the original directory for a project install, or add `--global` for a global install. A repository name is an installation source, not a skill name accepted by `remove`.

To select installed skills interactively, or remove a few by name:

```bash
npx --yes skills@1.5.26 remove
npx --yes skills@1.5.26 remove swiftdata app-intents --yes
```

<details>
<summary><strong>Remove all 37 skills from this repository</strong></summary>

Run this in the original installation directory. For a global installation, add `--global` before `--yes`.

```bash
npx --yes skills@1.5.26 remove \
  app-intents app-store-readiness apple-accessibility apple-build-tools \
  apple-focus apple-media apple-notifications background-execution \
  cloudkit-sync composable-architecture core-data foundation-models \
  generating-swift-package-docs grdb haptics ios-26-platform ios-hig \
  localization modern-swift sqlite-data storekit swift-architecture \
  swift-diagnostics swift-formatting swift-networking swift-observability \
  swift-performance swift-security swift-style swift-testing swiftdata \
  swiftui-advanced swiftui-patterns uikit-integration urlsession-networking \
  widgets-live-activities xctest-ui-testing --yes
```

This removes the listed names from **all agents in the selected scope**, including shared copies, and updates the installation record. Other skill names are left alone. If you installed only a subset, CLI 1.5.26 removes the matching installed names.

</details>

To target only one agent, add `--agent codex`; shared folders may remain when another detected agent uses them. Do not use `--all` or `--skill '*'` to remove just this bundle: those selectors include unrelated installed skills.

Run `list` again with the same scope to verify removal, then start a new agent session. Removing installed skills does not delete your source checkout. For a plugin installation, use the plugin removal commands below instead.

## Install as a plugin

Choose either this route or `npx skills` for the same agent to avoid duplicate skill entries. Plugin commands do not manage copies installed by the Skills CLI.

### Codex CLI

Requires a Codex CLI version that exposes `codex plugin --help`.

```bash
codex plugin marketplace add gaeng2y/swift-engineering-skills
codex plugin add swift-engineering@swift-engineering-skills
```

To uninstall:

```bash
codex plugin remove swift-engineering@swift-engineering-skills
```

For a local marketplace, replace the repository source in the first command with the absolute checkout path. If you also want to unregister the marketplace after uninstalling, use `codex plugin marketplace remove swift-engineering-skills`.

### Claude Code

Run these commands inside Claude Code:

```text
/plugin marketplace add https://github.com/gaeng2y/swift-engineering-skills
/plugin install swift-engineering@claude-swift-engineering
```

To uninstall:

```text
/plugin uninstall swift-engineering@claude-swift-engineering
```

The marketplace names differ because the repository preserves its existing Codex and Claude manifests. See the [plugin guide](plugins/swift-engineering/README.md) for agent usage and [optional hook setup and removal](plugins/swift-engineering/hooks-scripts/README.md). Start a new session after plugin changes.

## Compatibility

| Capability | Codex plugin | Claude plugin | npx skills |
|---|---|---|---|
| Shared skills and bundled references/scripts | Yes | Yes | Yes |
| Claude agents and model selection | No | Yes | No |
| Claude command files | No | Yes | No |
| Optional Claude hooks | No | Manual setup | No |

Shared skills do not require a specific MCP server. Some Claude agents refer to Sosumi or external skills; those dependencies are not bundled. Use available documentation tools and official SDK references as appropriate.

Check your project's deployment target, language mode, architecture, and persistence framework before applying guidance. The bundle covers multiple OS generations; an iOS 26 skill does not raise your project's minimum OS. Packaging checks do not establish that an agent's generated Swift code works.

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

## Development

```text
.agents/plugins/marketplace.json              Codex marketplace
.claude-plugin/marketplace.json               Claude marketplace
plugins/swift-engineering/
  .codex-plugin/plugin.json                   Codex manifest
  .claude-plugin/plugin.json                  Claude manifest
  skills/<name>/SKILL.md                      Shared skills
  agents/                                    Claude agents
  commands/                                  Claude commands
  hooks-scripts/                             Optional Claude hooks
scripts/validate.py                          Distribution checks
tests/test_distribution.py                  Packaging regressions
```

Run from this repository's root with Python 3.10+ and Node.js 22.20+:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s tests
npx --yes skills@1.5.26 add . --list
```

The validator checks skill metadata, bundled links, the catalog, and plugin versions. Regression tests check failure detection; CI also installs into a temporary Codex project and compares bundled files. These checks do not run Swift apps, device tests, or agent behavior evaluations.

For a contribution, keep skills self-contained, give each description a specific activation boundary, and use relative links for bundled resources. Update the catalog and the full-bundle removal list when adding or removing skills. Record sources and license requirements in [source review](docs/source-review.md).

When preparing a release, the existing helper requires `jq`:

```bash
bash plugins/swift-engineering/scripts/bump-plugin-version.sh minor
```

It updates both plugin versions, the Claude marketplace version, and the plugin README. Pushing makes changes available to remote installers; no npm publish is required.

## License and credits

[MIT](LICENSE). Original toolkit by John Rogers. The 20 skills added in 0.2.0 are original guidance informed by public topic indexes and primary documentation; see [source review](docs/source-review.md).
