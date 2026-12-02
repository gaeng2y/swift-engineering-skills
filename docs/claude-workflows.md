# Claude workflows

The [six domain plugins](distribution.md#plugin-bundles) distribute 11 Claude agents. Install the bundles needed by the workflow; agent names are qualified by their owning plugin. Codex and `npx skills` load shared skills, not these agent definitions.

## Claude agents

These names and model settings come from the bundled agent files. `inherit` uses the parent session's model; `opus` and `haiku` are Claude model aliases, not Codex settings.

| Agent | Purpose | Model |
|---|---|---|
| [swift-ui:swift-ui-design](../plugins/swift-ui/agents/swift-ui-design.md) | Analyze designs and plan UI behavior | opus |
| [swift-architecture:swift-architect](../plugins/swift-architecture/agents/swift-architect.md) | Plan feature boundaries, persistence, and implementation | opus |
| [swift-architecture:tca-architect](../plugins/swift-architecture/agents/tca-architect.md) | Design TCA state, actions, effects, and dependencies | opus |
| [swift-architecture:tca-engineer](../plugins/swift-architecture/agents/tca-engineer.md) | Implement TCA features | inherit |
| [swift-language:swift-engineer](../plugins/swift-language/agents/swift-engineer.md) | Implement models, services, and other Swift logic | inherit |
| [swift-ui:swiftui-specialist](../plugins/swift-ui/agents/swiftui-specialist.md) | Implement SwiftUI views | inherit |
| [swift-quality:swift-test-creator](../plugins/swift-quality/agents/swift-test-creator.md) | Write Swift Testing unit and integration tests | inherit |
| [swift-quality:swift-code-reviewer](../plugins/swift-quality/agents/swift-code-reviewer.md) | Review correctness, security, performance, and UI conventions | inherit |
| [swift-language:swift-modernizer](../plugins/swift-language/agents/swift-modernizer.md) | Migrate existing Swift patterns | inherit |
| [swift-quality:swift-documenter](../plugins/swift-quality/agents/swift-documenter.md) | Write API and project documentation | haiku |
| [swift-language:swift-search](../plugins/swift-language/agents/search.md) | Search code and return focused results | haiku |

Ask Claude to use the relevant agent, for example:

```text
Use the swift-architecture:swift-architect agent to plan this feature.
Keep the existing persistence engine and do not edit implementation files.
```

See [Claude's subagent documentation](https://code.claude.com/docs/en/sub-agents) for delegation behavior. Planning agents are instructed not to modify implementation files; review their tool access separately if you need an enforced read-only boundary.

### Example feature workflow

Choose the steps needed for the task. The plugins supply agent instructions, not an automatic pipeline.

1. Ask `swift-ui:swift-ui-design` to analyze a supplied design, when needed.
2. Ask `swift-architecture:swift-architect` for a plan. For an existing TCA feature, use `swift-architecture:tca-architect` for reducer details.
3. After approving implementation, use `swift-architecture:tca-engineer` or `swift-language:swift-engineer`, and `swift-ui:swiftui-specialist` for the UI.
4. Use `swift-quality:swift-test-creator` for unit/integration tests and `swift-quality:swift-code-reviewer` for review. Run the relevant build and tests separately.
5. Use `swift-quality:swift-documenter` when public behavior or APIs need documentation.

If work spans sessions, explicitly request a plan at a path such as `docs/plans/<feature>.md`, and pass it to the next agent. Include the goal, affected files, decisions, completed work, test results, and remaining steps. Agent definitions do not guarantee that a plan file is created or maintained automatically.

### Project compatibility

Several original Claude agents assume iOS 26+, Swift 6.2, SwiftUI, and particular architecture conventions. Read the selected agent before applying it to an older or mixed UIKit/SwiftUI project. State the actual deployment target, architecture, persistence framework, and migration scope in your request.

Some agents also refer to the Sosumi documentation MCP server or an external `programming-swift` skill. Those tools are not included in this repository. These references are optional. Agents preload only skills in their own plugin and use official documentation or local SDK interfaces when other tools or plugins are unavailable.

Keep XCTest for UI automation, performance metrics, and existing tests outside a requested migration. Shared SwiftData, Core Data, and UIKit skills support projects using those frameworks.

## Optional hooks

The two `UserPromptSubmit` scripts in `swift-architecture/hooks-scripts` print instructions for explicit skill or agent evaluation. They are not enabled by any plugin manifest or by `npx skills`, and they do not perform Git automation.

See [hook setup, validation, and removal](../plugins/swift-architecture/hooks-scripts/README.md). These are legacy Claude prompts; inspect their tool and skill names before enabling them in a current client.

## Commands and prompts

The `swift-architecture` plugin owns the [snapshot, restore, and reflection commands](../plugins/swift-architecture/commands/), [five-whys](../plugins/swift-architecture/rules/five-whys.md), and [thinking-partner](../plugins/swift-architecture/rules/thinking-partner.md) prompts.

Use `/swift-architecture:snapshot`, `/swift-architecture:restore-snapshot`, or `/swift-architecture:reflect` when needed. These commands are separate from the shared skills and are not installed by `npx skills`.

## Contributing

Keep agent names, descriptions, tool access, model settings, and referenced resources consistent with their actual role. Verify changed workflows in the target client and report what ran. See [repository checks](distribution.md#development) and [source/license notes](source-review.md).
