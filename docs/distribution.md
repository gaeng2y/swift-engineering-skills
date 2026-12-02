# Installation, skill catalog, and development

**43 Swift and Apple platform skills** for Codex CLI, Claude Code, and other [Agent Skills](https://agentskills.io/)-compatible tools. The skills are organized into **6 domain plugins and the Poteto workflow plugin**, with **11 specialized agents** distributed across the Claude plugins. Codex, Claude, and the Skills CLI use the same skill folders.

[Install](#install-with-npx) · [Update](#update-skills) · [Uninstall](#uninstall-skills) · [Plugin bundles](#plugin-bundles) · [Plugin installation](#install-as-a-plugin) · [Skill catalog](#skill-catalog) · [Contributing](#development)

## Install with npx

The examples use the tested [Skills CLI](https://github.com/vercel-labs/skills) version **1.5.26**, which requires **Node.js 22.20+**. No separate npm package or custom installer is needed for this repository.

### In one project

Open the Swift project where you want to use the skills, then run:

```bash
cd /path/to/your-swift-project
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills \
  --agent codex --skill '*' --yes
```

This installs all 43 skills into that project's `.agents/skills/` and records them in `skills-lock.json`. The working directory determines the installation location; it does not have to be this repository.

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

# Install all skills for both Codex and Claude Code.
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills \
  --agent codex claude-code --skill '*' --yes
```

To install a whole domain, use its plugin directory as the source:

```bash
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/swift-ui \
  --agent codex --skill '*' --yes
```

This installs the 8 UI skills. Replace `swift-ui` with another [bundle name](#plugin-bundles) to select a different domain. The original repository-wide command still discovers all 43 skills, and `--skill` names are unchanged.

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

You can also describe the task normally and let the agent select a relevant skill. See [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) for supported locations and [the Claude plugin guide](../docs/claude-workflows.md) for its additional agents.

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
<summary><strong>Remove all 43 skills from this repository</strong></summary>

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
  widgets-live-activities xctest-ui-testing \
  poteto-work poteto-grill poteto-tdd poteto-prove poteto-verify poteto-review --yes
```

This removes the listed names from **all agents in the selected scope**, including shared copies, and updates the installation record. Other skill names are left alone. If you installed only a subset, CLI 1.5.26 removes the matching installed names.

</details>

To target only one agent, add `--agent codex`; shared folders may remain when another detected agent uses them. Do not use `--all` or `--skill '*'` to remove just this bundle: those selectors include unrelated installed skills.

Run `list` again with the same scope to verify removal, then start a new agent session. Removing installed skills does not delete your source checkout. For a plugin installation, use the plugin removal commands below instead.

## Plugin bundles

Each domain is an independent plugin with its own manifests, README, and install/removal lifecycle. No other Swift plugin is required.

| Plugin | Scope | Skills |
|---|---|---|
| [swift-language](../plugins/swift-language/README.md) | Swift concurrency, language conventions, and date and number formatting. | 3 |
| [swift-ui](../plugins/swift-ui/README.md) | SwiftUI, UIKit integration, accessibility, focus, HIG, haptics, and localization. | 8 |
| [swift-architecture](../plugins/swift-architecture/README.md) | Feature boundaries, dependency design, TCA, and Claude planning workflows. | 2 |
| [swift-data](../plugins/swift-data/README.md) | SwiftData, Core Data, SQLite, GRDB, and CloudKit synchronization. | 5 |
| [swift-platform](../plugins/swift-platform/README.md) | Networking, App Intents, widgets, background work, media, notifications, StoreKit, and Apple platform APIs. | 10 |
| [swift-quality](../plugins/swift-quality/README.md) | Testing, diagnostics, observability, performance, security, build tools, documentation, and App Store readiness. | 9 |
| [poteto](../plugins/poteto/README.md) | Korean workflow for planning, test-first development, diff review, evidence, and simulator checks. | 6 |

## Install as a plugin

Choose either this route or `npx skills` for the same agent to avoid duplicate skill entries. Plugin commands do not manage copies installed by the Skills CLI.

### Codex CLI

Requires a Codex CLI version that exposes `codex plugin --help`. Register the marketplace once, then install the domains you need:

```bash
codex plugin marketplace add gaeng2y/swift-engineering-skills
codex plugin add swift-language@swift-engineering-skills
codex plugin add swift-ui@swift-engineering-skills
codex plugin add swift-architecture@swift-engineering-skills
```

Also available: `swift-data`, `swift-platform`, `swift-quality`, and `poteto`. To uninstall one bundle:

```bash
codex plugin remove swift-ui@swift-engineering-skills
```

For a local marketplace, replace the repository source in the first command with the absolute checkout path. To unregister the marketplace after removing its plugins, use `codex plugin marketplace remove swift-engineering-skills`.

### Claude Code

Run these commands inside Claude Code:

```text
/plugin marketplace add https://github.com/gaeng2y/swift-engineering-skills
/plugin install swift-language@claude-swift-engineering
/plugin install swift-ui@claude-swift-engineering
/plugin install swift-architecture@claude-swift-engineering
```

Also available: `swift-data`, `swift-platform`, `swift-quality`, and `poteto`. To uninstall one bundle:

```text
/plugin uninstall swift-ui@claude-swift-engineering
```

Marketplace names are unchanged: `swift-engineering-skills` for Codex and `claude-swift-engineering` for Claude. See [Claude workflows](../docs/claude-workflows.md) for agent usage and [optional hook setup and removal](../plugins/swift-architecture/hooks-scripts/README.md). Start a new session after plugin changes.

### Migrate from the 0.2.0 plugin

The single `swift-engineering` plugin is replaced by the six bundles in 0.3.0. Remove it in the client where you installed it, refresh the registered marketplace, then install the desired bundles above. Install the original six domain bundles to retain all 37 skills.

```bash
# Codex CLI
codex plugin remove swift-engineering@swift-engineering-skills
codex plugin marketplace upgrade swift-engineering-skills
```

```text
# Claude Code
/plugin uninstall swift-engineering@claude-swift-engineering
/plugin marketplace update claude-swift-engineering
```

Claude agent and command namespaces now use their owning bundle, for example `swift-architecture:swift-architect` and `/swift-architecture:snapshot`. If you configured the optional hooks, update any checkout paths or symlink targets from `plugins/swift-engineering/hooks-scripts` to `plugins/swift-architecture/hooks-scripts`.

For `npx skills` installations, rerun your original `add` command to refresh the files and installation record. Skill names and the repository source are unchanged; no plugin migration is needed.

## Compatibility

| Capability | Codex plugin | Claude plugin | npx skills |
|---|---|---|---|
| Shared skills and bundled references/scripts | Yes | Yes | Yes |
| Claude agents and model selection | No | Yes | No |
| Claude command files | No | swift-architecture | No |
| Optional Claude hooks | No | swift-architecture, manual setup | No |

Shared skills do not require a specific MCP server. Some Claude agents refer to Sosumi or external skills; those dependencies are not bundled. Use available documentation tools and official SDK references as appropriate.

Check your project's deployment target, language mode, architecture, and persistence framework before applying guidance. The bundle covers multiple OS generations; an iOS 26 skill does not raise your project's minimum OS. Packaging checks do not establish that an agent's generated Swift code works.

## Skill catalog

### Swift Language

| Skill | Area |
|---|---|
| [modern-swift](../plugins/swift-language/skills/modern-swift/SKILL.md) | Modern Swift (6.2+) |
| [swift-style](../plugins/swift-language/skills/swift-style/SKILL.md) | Swift Style Guide |
| [swift-formatting](../plugins/swift-language/skills/swift-formatting/SKILL.md) | Formatting and Calendar Semantics |

### Swift UI

| Skill | Area |
|---|---|
| [swiftui-patterns](../plugins/swift-ui/skills/swiftui-patterns/SKILL.md) | SwiftUI Patterns (iOS 17+) |
| [swiftui-advanced](../plugins/swift-ui/skills/swiftui-advanced/SKILL.md) | SwiftUI Advanced |
| [uikit-integration](../plugins/swift-ui/skills/uikit-integration/SKILL.md) | UIKit Integration |
| [ios-hig](../plugins/swift-ui/skills/ios-hig/SKILL.md) | iOS Human Interface Guidelines |
| [apple-accessibility](../plugins/swift-ui/skills/apple-accessibility/SKILL.md) | Apple Accessibility |
| [apple-focus](../plugins/swift-ui/skills/apple-focus/SKILL.md) | Focus and Keyboard Navigation |
| [haptics](../plugins/swift-ui/skills/haptics/SKILL.md) | Haptics |
| [localization](../plugins/swift-ui/skills/localization/SKILL.md) | Localization |

### Swift Architecture

| Skill | Area |
|---|---|
| [swift-architecture](../plugins/swift-architecture/skills/swift-architecture/SKILL.md) | Swift Architecture |
| [composable-architecture](../plugins/swift-architecture/skills/composable-architecture/SKILL.md) | The Composable Architecture (TCA) |

### Swift Data

| Skill | Area |
|---|---|
| [swiftdata](../plugins/swift-data/skills/swiftdata/SKILL.md) | SwiftData |
| [core-data](../plugins/swift-data/skills/core-data/SKILL.md) | Core Data |
| [sqlite-data](../plugins/swift-data/skills/sqlite-data/SKILL.md) | SQLite Data |
| [grdb](../plugins/swift-data/skills/grdb/SKILL.md) | GRDB |
| [cloudkit-sync](../plugins/swift-data/skills/cloudkit-sync/SKILL.md) | CloudKit Synchronization |

### Swift Platform

| Skill | Area |
|---|---|
| [swift-networking](../plugins/swift-platform/skills/swift-networking/SKILL.md) | Swift Networking |
| [urlsession-networking](../plugins/swift-platform/skills/urlsession-networking/SKILL.md) | URLSession HTTP Networking |
| [app-intents](../plugins/swift-platform/skills/app-intents/SKILL.md) | App Intents |
| [widgets-live-activities](../plugins/swift-platform/skills/widgets-live-activities/SKILL.md) | Widgets and Live Activities |
| [background-execution](../plugins/swift-platform/skills/background-execution/SKILL.md) | Background Execution |
| [apple-notifications](../plugins/swift-platform/skills/apple-notifications/SKILL.md) | Apple Notifications |
| [apple-media](../plugins/swift-platform/skills/apple-media/SKILL.md) | Apple Media |
| [storekit](../plugins/swift-platform/skills/storekit/SKILL.md) | StoreKit |
| [foundation-models](../plugins/swift-platform/skills/foundation-models/SKILL.md) | Foundation Models |
| [ios-26-platform](../plugins/swift-platform/skills/ios-26-platform/SKILL.md) | iOS 26 Platform |

### Swift Quality

| Skill | Area |
|---|---|
| [swift-testing](../plugins/swift-quality/skills/swift-testing/SKILL.md) | Swift Testing Framework |
| [xctest-ui-testing](../plugins/swift-quality/skills/xctest-ui-testing/SKILL.md) | XCTest UI and Performance Testing |
| [swift-diagnostics](../plugins/swift-quality/skills/swift-diagnostics/SKILL.md) | Swift Diagnostics |
| [swift-observability](../plugins/swift-quality/skills/swift-observability/SKILL.md) | Swift Observability |
| [swift-performance](../plugins/swift-quality/skills/swift-performance/SKILL.md) | Swift Performance |
| [swift-security](../plugins/swift-quality/skills/swift-security/SKILL.md) | Swift Security |
| [apple-build-tools](../plugins/swift-quality/skills/apple-build-tools/SKILL.md) | Apple Build Tools |
| [app-store-readiness](../plugins/swift-quality/skills/app-store-readiness/SKILL.md) | App Store Readiness |
| [generating-swift-package-docs](../plugins/swift-quality/skills/generating-swift-package-docs/SKILL.md) | Swift Package Documentation Generator |

### Poteto

| Skill | Area |
|---|---|
| [poteto-work](../plugins/poteto/skills/poteto-work/SKILL.md) | Run the full development workflow |
| [poteto-grill](../plugins/poteto/skills/poteto-grill/SKILL.md) | Agree on requirements and verification criteria |
| [poteto-tdd](../plugins/poteto/skills/poteto-tdd/SKILL.md) | Implement a behavior through tests |
| [poteto-prove](../plugins/poteto/skills/poteto-prove/SKILL.md) | Report evidence per requirement |
| [poteto-verify](../plugins/poteto/skills/poteto-verify/SKILL.md) | Verify user flows in the simulator |
| [poteto-review](../plugins/poteto/skills/poteto-review/SKILL.md) | Review the diff against requirements and project rules |

## Development

Place each skill in its owning domain plugin. Keep skill names unique across the repository so the Skills CLI can install all bundles together.

```text
.agents/plugins/marketplace.json              Codex marketplace (7 entries)
.claude-plugin/marketplace.json               Claude marketplace (7 entries)
plugins/<bundle>/
  .codex-plugin/plugin.json                   Codex manifest
  .claude-plugin/plugin.json                  Claude manifest
  README.md                                  Bundle scope and usage
  skills/<name>/SKILL.md                      Shared skills and resources
  agents/                                    Claude agents, where applicable
plugins/swift-architecture/
  commands/                                  Claude commands
  hooks-scripts/                             Optional Claude hooks
  rules/                                     Discussion prompts
plugins/swift-quality/scripts/                Simulator helper
scripts/validate.py                           Distribution checks
scripts/verify-install.py                     Isolated Skills CLI install checks
tests/test_distribution.py                    Packaging regressions
```

Run from this repository's root with Python 3.10+, Node.js 22.20+, and `jq`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s tests
npx --yes skills@1.5.26 add . --list
python scripts/verify-install.py
```

The validator checks skill metadata, bundled links, catalog ownership, both marketplaces, per-plugin versions, and agent skill preloads. Regression tests check failure detection. The install check installs all 43 skills for Codex and Claude in temporary projects, then each domain separately for Codex, and compares bundled files. It does not install into your personal agent configuration. These checks do not run Swift apps, device tests, or agent behavior evaluations.

For a contribution, keep skills self-contained, give each description a specific activation boundary, and use relative links for bundled resources. Update the catalog in this guide, the owning plugin README, and removal lists when adding or removing skills. Record sources and license requirements in [source review](../docs/source-review.md).

Each bundle can release independently. To bump one plugin, run the existing helper with its name (`jq` required):

```bash
bash scripts/bump-plugin-version.sh swift-ui minor
```

It updates that plugin's manifests, its Claude marketplace version, and its README. Pushing makes changes available to remote installers; no npm publish is required.

## License and credits

[MIT](../LICENSE). Original toolkit by John Rogers. The 20 skills added in 0.2.0 are original guidance informed by public topic indexes and primary documentation; see [source review](../docs/source-review.md).
