# Optional Claude Code hooks

These scripts add skill-selection or agent-selection instructions to Claude Code's `UserPromptSubmit` context. They are **not installed or enabled automatically**, do not apply to Codex, and do not run Git commands.

| Script | Purpose |
|---|---|
| [skill-forced-eval-hook.sh](UserPromptSubmit/skill-forced-eval-hook.sh) | Ask Claude to evaluate and activate relevant skills before implementation |
| [agent-forced-eval-hook.sh](UserPromptSubmit/agent-forced-eval-hook.sh) | Ask Claude to evaluate and delegate work to relevant agents |

The scripts contain legacy tool and skill names. Review them against the tools available in your Claude session before enabling them. Their output is prompt guidance, not a guarantee that evaluation or delegation occurs.

## Set up

Use a stable local checkout. From the repository root:

```bash
mkdir -p "$HOME/.claude"
ln -s "$PWD/plugins/swift-architecture/hooks-scripts" "$HOME/.claude/hooks-scripts"
```

If `~/.claude/hooks-scripts` already exists, inspect it and choose a different link name if necessary. Do not replace an existing directory or link without checking what uses it.

Merge this example into `~/.claude/settings.json`, preserving your existing settings and hook entries:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "bash \"$HOME/.claude/hooks-scripts/UserPromptSubmit/skill-forced-eval-hook.sh\""
          }
        ]
      }
    ]
  }
}
```

To enable agent evaluation as well, add another command entry for `agent-forced-eval-hook.sh`. Run these shell scripts with `bash`; using `cat` prints their shell wrapper as well as the intended instructions.

This example configures a user-level hook for all Claude projects. For project-specific configuration, see [Claude's hooks reference](https://code.claude.com/docs/en/hooks).

## Verify

Inspect the output without starting an agent workflow:

```bash
bash "$HOME/.claude/hooks-scripts/UserPromptSubmit/skill-forced-eval-hook.sh"
```

Then start a new Claude session and verify the configured hook runs on prompt submission. A successful shell invocation only checks that the prompt text can be emitted.

## Remove

1. Remove only the command entries you added from the matching settings file. Preserve other hooks and settings.
2. If you created the symlink above, verify its target with `readlink "$HOME/.claude/hooks-scripts"`, then remove that link:

   ```bash
   unlink "$HOME/.claude/hooks-scripts"
   ```

3. Start a new Claude session and check that the hook no longer runs.

Removing a plugin or running `skills remove` does not undo these manual settings. Removing the symlink does not delete the source checkout.

See the [plugin guide](../README.md) and [installation guide](../../../docs/distribution.md#install-with-npx) for the shared skills.
