# Swift Architecture

**Version:** 0.3.0

Feature boundaries, dependency design, TCA, and Claude planning workflows. This plugin contains **2 skills** shared by Codex and Claude Code.

## Skills

- [swift-architecture](skills/swift-architecture/SKILL.md)
- [composable-architecture](skills/composable-architecture/SKILL.md)

## Install and remove

Register the marketplace once using the [repository instructions](../../docs/distribution.md#install-as-a-plugin), then install this bundle:

```bash
codex plugin add swift-architecture@swift-engineering-skills
# Remove this bundle:
codex plugin remove swift-architecture@swift-engineering-skills
```

Inside Claude Code:

```text
/plugin install swift-architecture@claude-swift-engineering
/plugin uninstall swift-architecture@claude-swift-engineering
```

For skill-only installation, run from the destination project:

```bash
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/swift-architecture \
  --agent codex --skill '*' --yes
```

Add `--global` for all projects. Remove this bundle's skill names from the original installation directory (or add `--global` for a global installation):

```bash
npx --yes skills@1.5.26 remove swift-architecture composable-architecture --yes
```

Removal by name affects all agents in that scope. Other skill names are preserved. Use one installation route per agent; see [scope, updates, and removal details](../../docs/distribution.md#uninstall-skills).

## Claude agents

- [swift-architecture:swift-architect](agents/swift-architect.md)
- [swift-architecture:tca-architect](agents/tca-architect.md)
- [swift-architecture:tca-engineer](agents/tca-engineer.md)

Agent skill preloads stay within this plugin. Skills mentioned from other plugins are optional and are used only when installed. See [Claude workflows](../../docs/claude-workflows.md) for agent roles, model settings, and project compatibility.

## Optional Claude workflows

- [Commands](commands/): `/swift-architecture:snapshot`, `/swift-architecture:restore-snapshot`, and `/swift-architecture:reflect`.
- [Hooks](hooks-scripts/README.md): manual setup and removal; disabled by default.
- [Five whys](rules/five-whys.md) and [thinking partner](rules/thinking-partner.md): discussion prompts.

## Development

Keep each skill self-contained. Run the [repository checks](../../docs/distribution.md#development) after changing manifests, skills, or agents. Plugin metadata checks do not exercise Swift apps or agent behavior.

[MIT](LICENSE). Original toolkit by John Rogers.
