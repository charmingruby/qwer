# qwer

My personal collection of agent skills.

## Skills

| Skill | When to use |
| --- | --- |
| [`erebor-maintain`](skills/erebor-maintain/SKILL.md) | Implement or fix reusable infrastructure in Erebor. |
| [`git-workflow`](skills/git-workflow/SKILL.md) | Follow repository conventions for issues, branches, commits, and pull requests. |
| [`lab-docs`](skills/lab-docs/SKILL.md) | Understand Lab conventions, find relevant guides, or see how a service applies a pattern. |
| [`lab-impl`](skills/lab-impl/SKILL.md) | Implement a feature, fix a bug, or change behavior in a Lab service. |
| [`qwer-update`](skills/qwer-update/SKILL.md) | Replace installed qwer skills with the latest versions from `main`. |

See the [shared Git workflow conventions](skills/git-workflow/references/workflow.md).

## Install

Install or update all skills for Codex and OpenCode using your GitHub credentials.

```sh
npx skills add https://github.com/charmingruby/qwer/tree/main --skill '*' --agent codex opencode --global --yes
```
