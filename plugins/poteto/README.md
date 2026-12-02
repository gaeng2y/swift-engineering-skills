# Poteto 🥔

**Version:** 0.2.0

Use Poteto to agree on what a Swift feature should do, implement one behavior at a time, and record what you verified. The [Poteto mode walkthrough](../../README.md#poteto-mode) follows a duplicate-save bug from the first design question to the regression test.

| Skill | When to use it |
|---|---|
| [poteto-grill](skills/poteto-grill/SKILL.md) | Clarify an open design question and agree on observable behavior. |
| [poteto-tdd](skills/poteto-tdd/SKILL.md) | Reproduce a bug with a failing test or capture existing behavior before a refactor. |
| [poteto-work](skills/poteto-work/SKILL.md) | Run the whole workflow for a feature, bug fix, or refactor. |
| [poteto-review](skills/poteto-review/SKILL.md) | Review the diff against the requirements and the project's conventions. |
| [poteto-prove](skills/poteto-prove/SKILL.md) | Explain what evidence supports each requirement and what still needs checking. |
| [poteto-verify](skills/poteto-verify/SKILL.md) | Drive the iOS simulator through the agreed routes or check a project's feature map. |

## Install and remove

Follow the [repository installation guide](../../README.md#install-with-npx) for remote, global, and marketplace installs. To try a local checkout, run this in the destination project:

```bash
npx --yes skills@1.5.26 add /path/to/swift-engineering-skills/plugins/poteto \
  --agent codex --skill '*' --yes
```

For a single skill, replace `--skill '*'` with `--skill poteto-grill`. In a new Codex session, invoke it with `$poteto-grill`. In the Claude plugin, use `/poteto:poteto-grill`.

To remove an installation, use the [instructions for your original installation method and scope](../../README.md#update-and-uninstall).

## Upgrading from 0.1.0

Version 0.2.0 renamed `poteto-girll` to `poteto-grill`. If you used the Skills CLI, remove the old name from the original installation directory, then install the current bundle. Use `--global` on both commands if the original installation was global.

```bash
npx --yes skills@1.5.26 remove poteto-girll --yes
npx --yes skills@1.5.26 add https://github.com/gaeng2y/swift-engineering-skills/tree/main/plugins/poteto \
  --agent codex --skill '*' --yes
```
