# Swift Data

**Version:** 0.3.0

SwiftData, Core Data, SQLite, GRDB, and CloudKit synchronization. This plugin contains **5 skills** shared by Codex and Claude Code.

## Skills

- [swiftdata](skills/swiftdata/SKILL.md)
- [core-data](skills/core-data/SKILL.md)
- [sqlite-data](skills/sqlite-data/SKILL.md)
- [grdb](skills/grdb/SKILL.md)
- [cloudkit-sync](skills/cloudkit-sync/SKILL.md)

## Install and remove

Register the marketplace once using the [repository instructions](../../docs/distribution.md#install-as-a-plugin), then install this bundle:

```bash
codex plugin add swift-data@swift-engineering-skills
# Remove this bundle:
codex plugin remove swift-data@swift-engineering-skills
```

Inside Claude Code:

```text
/plugin install swift-data@claude-swift-engineering
/plugin uninstall swift-data@claude-swift-engineering
```

For skill-only installation, run from the destination project:

```bash
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/swift-data \
  --agent codex --skill '*' --yes
```

Add `--global` for all projects. Remove this bundle's skill names from the original installation directory (or add `--global` for a global installation):

```bash
npx --yes skills@1.5.26 remove swiftdata core-data sqlite-data grdb cloudkit-sync --yes
```

Removal by name affects all agents in that scope. Other skill names are preserved. Use one installation route per agent; see [scope, updates, and removal details](../../docs/distribution.md#uninstall-skills).

## Development

Keep each skill self-contained. Run the [repository checks](../../docs/distribution.md#development) after changing manifests, skills, or agents. Plugin metadata checks do not exercise Swift apps or agent behavior.

[MIT](LICENSE). Original toolkit by John Rogers.
