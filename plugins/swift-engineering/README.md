# Swift Engineering Plugin

**Version:** 0.2.0

This plugin shares **37 skills** between Codex and Claude Code. The Claude plugin also includes **11 agents** and command files; its hooks require manual configuration. The project is experimental, and agent output still needs review and testing.

For installation, updates, removal, and the complete skill catalog, use the [repository guide](../../README.md). This page describes the additional Claude workflows.

## Choose an installation

| Route | What you get | Instructions |
|---|---|---|
| Skills CLI | Shared skill folders for your chosen agents | [npx installation](../../README.md#install-with-npx) |
| Codex plugin | Shared skills through a Codex marketplace | [Plugin installation](../../README.md#install-as-a-plugin) |
| Claude plugin | Shared skills, agents, and command files | [Plugin installation](../../README.md#install-as-a-plugin) |

Use one route per agent to avoid duplicate skill entries. Skills CLI copies are removed with `skills remove`; plugin copies are removed with that agent's plugin command. See [uninstall instructions](../../README.md#uninstall-skills).

## Use the shared skills

In Codex, start a new session in the target project and describe a task or invoke a skill:

```text
$urlsession-networking Trace cancellation and authentication through this request.
$swift-testing Add a focused regression test for the behavior we just changed.
```

The [37-skill catalog](../../README.md#skill-catalog) covers SwiftUI, concurrency, persistence, networking, system integrations, accessibility, testing, security, and delivery. Shared skills do not depend on Claude agent handoffs or a particular model.

## Claude agents

These names and model settings come from the bundled agent files. `inherit` uses the parent session's model; `opus` and `haiku` are Claude model aliases, not Codex settings.

| Agent | Purpose | Model |
|---|---|---|
| [swift-ui-design](agents/swift-ui-design.md) | Analyze designs and plan UI behavior | opus |
| [swift-architect](agents/swift-architect.md) | Plan feature boundaries, persistence, and implementation | opus |
| [tca-architect](agents/tca-architect.md) | Design TCA state, actions, effects, and dependencies | opus |
| [tca-engineer](agents/tca-engineer.md) | Implement TCA features | inherit |
| [swift-engineer](agents/swift-engineer.md) | Implement models, services, and other Swift logic | inherit |
| [swiftui-specialist](agents/swiftui-specialist.md) | Implement SwiftUI views | inherit |
| [swift-test-creator](agents/swift-test-creator.md) | Write Swift Testing unit and integration tests | inherit |
| [swift-code-reviewer](agents/swift-code-reviewer.md) | Review correctness, security, performance, and UI conventions | inherit |
| [swift-modernizer](agents/swift-modernizer.md) | Migrate existing Swift patterns | inherit |
| [swift-documenter](agents/swift-documenter.md) | Write API and project documentation | haiku |
| [search](agents/search.md) | Search code and return focused results | haiku |

Ask Claude to use the relevant agent, for example:

```text
Use the swift-engineering:swift-architect agent to plan this feature.
Keep the existing persistence engine and do not edit implementation files.
```

See [Claude's subagent documentation](https://code.claude.com/docs/en/sub-agents) for delegation behavior. Planning agents are instructed not to modify implementation files; review their tool access separately if you need an enforced read-only boundary.

### Example feature workflow

Choose the steps needed for the task. The plugin supplies agent instructions, not an automatic pipeline.

1. Ask `swift-ui-design` to analyze a supplied design, when needed.
2. Ask `swift-architect` for a plan. For an existing TCA feature, use `tca-architect` for reducer details.
3. After approving implementation, use `tca-engineer` or `swift-engineer`, and `swiftui-specialist` for the UI.
4. Use `swift-test-creator` for unit/integration tests and `swift-code-reviewer` for review. Run the relevant build and tests separately.
5. Use `swift-documenter` when public behavior or APIs need documentation.

If work spans sessions, explicitly request a plan at a path such as `docs/plans/<feature>.md`, and pass it to the next agent. Include the goal, affected files, decisions, completed work, test results, and remaining steps. Agent definitions do not guarantee that a plan file is created or maintained automatically.

### Project compatibility

Several original Claude agents assume iOS 26+, Swift 6.2, SwiftUI, and particular architecture conventions. Read the selected agent before applying it to an older or mixed UIKit/SwiftUI project. State the actual deployment target, architecture, persistence framework, and migration scope in your request.

Some agents also refer to the Sosumi documentation MCP server or an external `programming-swift` skill. Those tools are not included in this repository. Configure them if using that workflow, or explicitly direct the agent to available official documentation and local SDK interfaces.

Keep XCTest for UI automation, performance metrics, and existing tests outside a requested migration. Shared SwiftData, Core Data, and UIKit skills support projects using those frameworks.

## Optional hooks

The two bundled `UserPromptSubmit` scripts print instructions for explicit skill or agent evaluation. They are not enabled by either plugin manifest or by `npx skills`, and they do not perform Git automation.

See [hook setup, validation, and removal](hooks-scripts/README.md). These are legacy Claude prompts; inspect their tool and skill names before enabling them in a current client.

## Repository utilities

Run these from the repository root:

```bash
# Suggest a simulator identifier. Requires Xcode tools and jq.
bash plugins/swift-engineering/scripts/get-recent-simulator.sh

# Increment release metadata. Requires jq; changes files.
bash plugins/swift-engineering/scripts/bump-plugin-version.sh minor
```

The simulator helper chooses a booted, previously used, or available simulator. Check the returned destination's OS against your target before building; it is not a compatibility check.

The version helper updates the two plugin manifests, the Claude marketplace version, and this README. See [development checks](../../README.md#development) before committing a release.

Additional resources:

- [five-whys](rules/five-whys.md): root-cause analysis prompts.
- [thinking-partner](rules/thinking-partner.md): design discussion prompts.
- [command files](commands/): Claude session snapshot and reflection instructions.

## Contributing and validation

Keep agent names, descriptions, tool access, model settings, and referenced resources consistent with their actual role. Verify any changed workflow in the target client and report what ran. Metadata checks alone do not prove agent behavior or Swift runtime correctness.

Follow the [repository contribution guidance](../../README.md#development) and [source/license notes](../../docs/source-review.md). Report issues in the [GitHub repository](https://github.com/gaeng2y/swift-engineering-skills/issues).

## License

[MIT](../../LICENSE). Original toolkit by John Rogers.
