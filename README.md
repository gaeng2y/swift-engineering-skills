# Poteto 🥔 · Swift Engineering Skills

“You are a potato.” In Poteto mode, the agent digs through the code for facts, asks you to decide what the product should do, and checks the result against that decision. Start with `poteto-grill` to settle the behavior and `poteto-tdd` to implement it. The six Poteto skills work on their own. Another 37 skills cover specific Swift and Apple platform tasks.

[Installation](#install-with-npx) · [Update and removal](#update-and-uninstall) · [Poteto mode](#poteto-mode) · [Supporting Swift skills](#supporting-swift-skills)

## Install with npx

Use Node.js 22.20+ and run the command from the **project where you want to use the skills**. These examples use Skills CLI 1.5.26.

```bash
# Install the six Poteto skills for Codex in this project.
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/poteto \
  --agent codex --skill '*' --yes

# Or install Poteto and all 37 supporting Swift skills.
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills \
  --agent codex --skill '*' --yes
```

To install selected skills, replace `--skill '*'` with their names, for example `--skill poteto-grill poteto-tdd`. For Claude Code, use `--agent claude-code`. To install for both clients, use `--agent codex claude-code`. You can also pass the absolute path to a local checkout as the source.

| Scope | How to install | Where Codex finds the skills | Installation record |
|---|---|---|---|
| Current project | Run either command in the project | `.agents/skills/` | `skills-lock.json` |
| All projects | Add `--global` to the command | `~/.agents/skills/` | `~/.agents/.skill-lock.json` |

Running a project install from `~` creates a project record at `~/skills-lock.json`. Manage that installation from `~` without `--global`.

```bash
# Preview the catalog before installing.
npx --yes skills@1.5.26 add gaeng2y/swift-engineering-skills --list

# Check the installation, then start a new session in your project.
npx --yes skills@1.5.26 list --agent codex
```

For a global installation, add `--global` to the list command.

### Install as a plugin

You can also install Poteto through your client's marketplace. Choose one installation method per client to avoid duplicate skills.

**Codex CLI**

```bash
codex plugin marketplace add gaeng2y/swift-engineering-skills
codex plugin add poteto@swift-engineering-skills
```

**Claude Code** · Run inside a Claude session.

```text
/plugin marketplace add https://github.com/gaeng2y/swift-engineering-skills
/plugin install poteto@claude-swift-engineering
```

To add a supporting bundle, substitute its name for `poteto` in the install command. The original Claude agents and optional hooks are documented in the [Claude workflow guide](docs/claude-workflows.md).

## Update and uninstall

For an `npx skills` install, repeat the original `add` command with the same source, agents, skill names, and scope to update. To uninstall Poteto, run the following in the directory where you installed it. Add `--global` if you used it during installation.

```bash
npx --yes skills@1.5.26 remove \
  poteto-work poteto-grill poteto-tdd poteto-review poteto-prove poteto-verify --yes
```

This removes the matching names across agents in that scope. If you installed Poteto 0.1.0, see the [rename from poteto-girll to poteto-grill](plugins/poteto/README.md#upgrading-from-010).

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

For marketplace installs, use `codex plugin remove poteto@swift-engineering-skills` in Codex or `/plugin uninstall poteto@claude-swift-engineering` in Claude Code.

## Poteto mode

Start a new session in your Swift project. Call a skill by name for the stage you need. The examples below use Codex syntax. In the Claude plugin, use `/poteto:poteto-grill` and `/poteto:poteto-tdd`.

**1. Agree on what should happen with `poteto-grill`.**

```text
$poteto-grill What should happen if someone taps Save twice while editing a profile?
Trace the current save path, then ask me about the decisions the code leaves open.
Hold off on implementation.
```

The agent checks how the screen handles an in-flight request and what happens to edits after a failure. You might agree that a second tap sends no second request and that a failed save keeps the draft available for retry.

**2. Implement that agreement with `poteto-tdd`.**

```text
$poteto-tdd Implement those two conditions. Trigger a second tap while the first
request is pending. Show the failing assertion, make the fix, and rerun the test.
```

Continue in the same conversation so the agreed conditions carry over. If the expected behavior is already clear, start directly with TDD. For a behavior-preserving refactor, the workflow first establishes a passing test and reruns it after the change.

| Poteto skill | When to use it |
|---|---|
| `poteto-grill` | Turn a product decision into observable acceptance criteria. |
| `poteto-tdd` | Reproduce a failure, implement the fix, and rerun the same test. |
| `poteto-work` | Carry a feature, bug fix, or refactor from requirements through review and verification. |
| `poteto-review` | Check a diff against the agreed behavior and project conventions. |
| `poteto-prove` | Report the evidence for each requirement and what still needs checking. |
| `poteto-verify` | Follow a user's route through an iOS simulator and record what appears on screen. |

For the whole workflow, try `$poteto-work Fix duplicate profile saves and show how each requirement was verified.` A passing model test can demonstrate that one request was sent. To check what the person sees after tapping Save, use `poteto-verify` on the screen itself.

## Supporting Swift skills

Add a domain bundle when the task calls for it. For example, a profile form can use `swiftui-patterns` for view state and `swift-testing` for the regression test. Each bundle link opens its skill list and installation commands.

| Bundle | Included skills |
|---|---|
| [swift-language](plugins/swift-language/README.md) (3) | `modern-swift`, `swift-style`, `swift-formatting` |
| [swift-ui](plugins/swift-ui/README.md) (8) | `swiftui-patterns`, `swiftui-advanced`, `uikit-integration`, `ios-hig`, `apple-accessibility`, `apple-focus`, `haptics`, `localization` |
| [swift-architecture](plugins/swift-architecture/README.md) (2) | `swift-architecture`, `composable-architecture` |
| [swift-data](plugins/swift-data/README.md) (5) | `swiftdata`, `core-data`, `sqlite-data`, `grdb`, `cloudkit-sync` |
| [swift-platform](plugins/swift-platform/README.md) (10) | `swift-networking`, `urlsession-networking`, `app-intents`, `widgets-live-activities`, `background-execution`, `apple-notifications`, `apple-media`, `storekit`, `foundation-models`, `ios-26-platform` |
| [swift-quality](plugins/swift-quality/README.md) (9) | `swift-testing`, `xctest-ui-testing`, `swift-diagnostics`, `swift-observability`, `swift-performance`, `swift-security`, `apple-build-tools`, `app-store-readiness`, `generating-swift-package-docs` |

[Full catalog and development checks](docs/distribution.md) · [Sources and credits](docs/source-review.md) · [MIT license](LICENSE)
