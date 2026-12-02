# Swift Quality

**Version:** 0.3.0

Testing, diagnostics, observability, performance, security, build tools, documentation, and App Store readiness. This plugin contains **9 skills** shared by Codex and Claude Code.

## Skills

- [swift-testing](skills/swift-testing/SKILL.md)
- [xctest-ui-testing](skills/xctest-ui-testing/SKILL.md)
- [swift-diagnostics](skills/swift-diagnostics/SKILL.md)
- [swift-observability](skills/swift-observability/SKILL.md)
- [swift-performance](skills/swift-performance/SKILL.md)
- [swift-security](skills/swift-security/SKILL.md)
- [apple-build-tools](skills/apple-build-tools/SKILL.md)
- [app-store-readiness](skills/app-store-readiness/SKILL.md)
- [generating-swift-package-docs](skills/generating-swift-package-docs/SKILL.md)

## Install and remove

Register the marketplace once using the [repository instructions](../../docs/distribution.md#install-as-a-plugin), then install this bundle:

```bash
codex plugin add swift-quality@swift-engineering-skills
# Remove this bundle:
codex plugin remove swift-quality@swift-engineering-skills
```

Inside Claude Code:

```text
/plugin install swift-quality@claude-swift-engineering
/plugin uninstall swift-quality@claude-swift-engineering
```

For skill-only installation, run from the destination project:

```bash
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/swift-quality \
  --agent codex --skill '*' --yes
```

Add `--global` for all projects. Remove this bundle's skill names from the original installation directory (or add `--global` for a global installation):

```bash
npx --yes skills@1.5.26 remove swift-testing xctest-ui-testing swift-diagnostics swift-observability swift-performance swift-security apple-build-tools app-store-readiness generating-swift-package-docs --yes
```

Removal by name affects all agents in that scope. Other skill names are preserved. Use one installation route per agent; see [scope, updates, and removal details](../../docs/distribution.md#uninstall-skills).

## Claude agents

- [swift-quality:swift-code-reviewer](agents/swift-code-reviewer.md)
- [swift-quality:swift-documenter](agents/swift-documenter.md)
- [swift-quality:swift-test-creator](agents/swift-test-creator.md)

Agent skill preloads stay within this plugin. Skills mentioned from other plugins are optional and are used only when installed. See [Claude workflows](../../docs/claude-workflows.md) for agent roles, model settings, and project compatibility.

## Simulator helper

From the repository root, run `bash plugins/swift-quality/scripts/get-recent-simulator.sh` (Xcode tools and `jq` required). Check the returned simulator against your deployment target.

## Development

Keep each skill self-contained. Run the [repository checks](../../docs/distribution.md#development) after changing manifests, skills, or agents. Plugin metadata checks do not exercise Swift apps or agent behavior.

[MIT](LICENSE). Original toolkit by John Rogers.
