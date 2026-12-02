# Swift Platform

**Version:** 0.3.0

Networking, App Intents, widgets, background work, media, notifications, StoreKit, and Apple platform APIs. This plugin contains **10 skills** shared by Codex and Claude Code.

## Skills

- [swift-networking](skills/swift-networking/SKILL.md)
- [urlsession-networking](skills/urlsession-networking/SKILL.md)
- [app-intents](skills/app-intents/SKILL.md)
- [widgets-live-activities](skills/widgets-live-activities/SKILL.md)
- [background-execution](skills/background-execution/SKILL.md)
- [apple-notifications](skills/apple-notifications/SKILL.md)
- [apple-media](skills/apple-media/SKILL.md)
- [storekit](skills/storekit/SKILL.md)
- [foundation-models](skills/foundation-models/SKILL.md)
- [ios-26-platform](skills/ios-26-platform/SKILL.md)

## Install and remove

Register the marketplace once using the [repository instructions](../../docs/distribution.md#install-as-a-plugin), then install this bundle:

```bash
codex plugin add swift-platform@swift-engineering-skills
# Remove this bundle:
codex plugin remove swift-platform@swift-engineering-skills
```

Inside Claude Code:

```text
/plugin install swift-platform@claude-swift-engineering
/plugin uninstall swift-platform@claude-swift-engineering
```

For skill-only installation, run from the destination project:

```bash
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/swift-platform \
  --agent codex --skill '*' --yes
```

Add `--global` for all projects. Remove this bundle's skill names from the original installation directory (or add `--global` for a global installation):

```bash
npx --yes skills@1.5.26 remove swift-networking urlsession-networking app-intents widgets-live-activities background-execution apple-notifications apple-media storekit foundation-models ios-26-platform --yes
```

Removal by name affects all agents in that scope. Other skill names are preserved. Use one installation route per agent; see [scope, updates, and removal details](../../docs/distribution.md#uninstall-skills).

## Development

Keep each skill self-contained. Run the [repository checks](../../docs/distribution.md#development) after changing manifests, skills, or agents. Plugin metadata checks do not exercise Swift apps or agent behavior.

[MIT](LICENSE). Original toolkit by John Rogers.
