# qwer

Shared engineering guides and agent skills. Guides are grouped by the standard they describe.

## Lab

- [Lab guides](docs/lab/README.md)
- [lab-impl](skills/lab-impl/SKILL.md)

## Install all skills

Run this command to install every skill from qwer for Codex and OpenCode across your projects.

```sh
npx skills add charmingruby/qwer --skill '*' --agent codex opencode --global --yes
```

Add other supported agent IDs after `--agent` to install for those agents too.
