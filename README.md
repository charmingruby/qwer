# qwer

Shared engineering guides and agent skills. Guides are grouped by the standard they describe.

## Lab

- [Lab guides](docs/lab/README.md)
- [lab-impl](skills/lab-impl/SKILL.md)

## Install all skills

Install all qwer skills globally for Codex and OpenCode. The command uses
your existing Git credentials to access the private repository.

```sh
npx skills add charmingruby/qwer --skill '*' --agent codex opencode --global --yes
```

Use the GitHub repository as the install source so the Skills CLI includes the
shared guides in lab-impl. Installing from a local path can skip the link from
the skill to `docs/lab/`.
