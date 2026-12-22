# qwer

Shared agent skills and [Lab engineering guides](docs/lab/README.md).

## Install or update

Run this command to install or refresh all skills globally for Codex and
OpenCode. Access to the private repository uses your Git credentials.

```sh
npx skills add https://github.com/charmingruby/qwer/tree/main --skill '*' --agent codex opencode --global --yes
```

Install from GitHub so the CLI bundles the Lab guides with the Lab skills.

## Skills

| Skill | When to use |
| --- | --- |
| [`lab-docs`](skills/lab-docs/SKILL.md) | Understand Lab conventions, find relevant guides, or see how a service applies a pattern. |
| [`lab-impl`](skills/lab-impl/SKILL.md) | Implement a feature, fix a bug, or change behavior in a Lab service. |
| [`qwer-update`](skills/qwer-update/SKILL.md) | Replace installed qwer skills with the latest versions from `main`. |
