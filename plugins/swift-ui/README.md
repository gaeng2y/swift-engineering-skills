# Swift UI

**Version:** 0.3.0

SwiftUI, UIKit integration, accessibility, focus, HIG, haptics, and localization. This plugin contains **8 skills** shared by Codex and Claude Code.

## Skills

- [swiftui-patterns](skills/swiftui-patterns/SKILL.md)
- [swiftui-advanced](skills/swiftui-advanced/SKILL.md)
- [uikit-integration](skills/uikit-integration/SKILL.md)
- [ios-hig](skills/ios-hig/SKILL.md)
- [apple-accessibility](skills/apple-accessibility/SKILL.md)
- [apple-focus](skills/apple-focus/SKILL.md)
- [haptics](skills/haptics/SKILL.md)
- [localization](skills/localization/SKILL.md)

## Install and remove

Register the marketplace once using the [repository instructions](../../docs/distribution.md#install-as-a-plugin), then install this bundle:

```bash
codex plugin add swift-ui@swift-engineering-skills
# Remove this bundle:
codex plugin remove swift-ui@swift-engineering-skills
```

Inside Claude Code:

```text
/plugin install swift-ui@claude-swift-engineering
/plugin uninstall swift-ui@claude-swift-engineering
```

For skill-only installation, run from the destination project:

```bash
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/swift-ui \
  --agent codex --skill '*' --yes
```

Add `--global` for all projects. Remove this bundle's skill names from the original installation directory (or add `--global` for a global installation):

```bash
npx --yes skills@1.5.26 remove swiftui-patterns swiftui-advanced uikit-integration ios-hig apple-accessibility apple-focus haptics localization --yes
```

Removal by name affects all agents in that scope. Other skill names are preserved. Use one installation route per agent; see [scope, updates, and removal details](../../docs/distribution.md#uninstall-skills).

## Claude agents

- [swift-ui:swift-ui-design](agents/swift-ui-design.md)
- [swift-ui:swiftui-specialist](agents/swiftui-specialist.md)

Agent skill preloads stay within this plugin. Skills mentioned from other plugins are optional and are used only when installed. See [Claude workflows](../../docs/claude-workflows.md) for agent roles, model settings, and project compatibility.

## Development

Keep each skill self-contained. Run the [repository checks](../../docs/distribution.md#development) after changing manifests, skills, or agents. Plugin metadata checks do not exercise Swift apps or agent behavior.

[MIT](LICENSE). Original toolkit by John Rogers.
