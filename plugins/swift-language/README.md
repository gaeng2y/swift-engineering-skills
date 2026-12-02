# Swift Language

**Version:** 0.3.0

Swift concurrency, language conventions, and date and number formatting. This plugin contains **3 skills** shared by Codex and Claude Code.

## Skills

- [modern-swift](skills/modern-swift/SKILL.md)
- [swift-style](skills/swift-style/SKILL.md)
- [swift-formatting](skills/swift-formatting/SKILL.md)

## Install and remove

Register the marketplace once using the [repository instructions](../../docs/distribution.md#install-as-a-plugin), then install this bundle:

```bash
codex plugin add swift-language@swift-engineering-skills
# Remove this bundle:
codex plugin remove swift-language@swift-engineering-skills
```

Inside Claude Code:

```text
/plugin install swift-language@claude-swift-engineering
/plugin uninstall swift-language@claude-swift-engineering
```

For skill-only installation, run from the destination project:

```bash
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/swift-language \
  --agent codex --skill '*' --yes
```

Add `--global` for all projects. Remove this bundle's skill names from the original installation directory (or add `--global` for a global installation):

```bash
npx --yes skills@1.5.26 remove modern-swift swift-style swift-formatting --yes
```

Removal by name affects all agents in that scope. Other skill names are preserved. Use one installation route per agent; see [scope, updates, and removal details](../../docs/distribution.md#uninstall-skills).

## Claude agents

- [swift-language:swift-search](agents/search.md)
- [swift-language:swift-engineer](agents/swift-engineer.md)
- [swift-language:swift-modernizer](agents/swift-modernizer.md)

Agent skill preloads stay within this plugin. Skills mentioned from other plugins are optional and are used only when installed. See [Claude workflows](../../docs/claude-workflows.md) for agent roles, model settings, and project compatibility.

## Development

Keep each skill self-contained. Run the [repository checks](../../docs/distribution.md#development) after changing manifests, skills, or agents. Plugin metadata checks do not exercise Swift apps or agent behavior.

[MIT](LICENSE). Original toolkit by John Rogers.
