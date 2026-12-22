# qwer

Shared engineering guides and agent skills. Guides are grouped by the standard they describe.

## Lab

- [Lab guides](docs/lab/README.md)
- [lab-docs](skills/lab-docs/SKILL.md)
- [lab-impl](skills/lab-impl/SKILL.md)

## Install all skills

Install all qwer skills globally for Codex and OpenCode. The command uses
your existing Git credentials to access the private repository.

```sh
npx skills add https://github.com/charmingruby/qwer/tree/main --skill '*' --agent codex opencode --global --yes
```

Use the GitHub repository as the install source so the Skills CLI includes the
shared guides in the Lab skills. Installing from a local path can skip the links from
the skills to `docs/lab/`.

To refresh an existing installation from `main`, run the same command or use
[`qwer-update`](skills/qwer-update/SKILL.md). The refresh replaces the installed
copies of qwer skills.
