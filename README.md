# qwer

Shared engineering guides and agent skills. Guides are grouped by the standard they describe.

## Lab

- [Lab guides](docs/lab/README.md)
- [lab-impl](skills/lab-impl/SKILL.md)

## Install all skills

Use the GitHub CLI to run the installer without cloning qwer. Sign in with
`gh auth login` and run `gh auth setup-git` so the skills CLI can access the
private repository.

```sh
gh api -H 'Accept: application/vnd.github.raw+json' repos/charmingruby/qwer/contents/install.sh | sh
```

The installer targets Codex and OpenCode by default. To choose specific agents,
replace the final `sh` with `sh -s --` followed by their IDs.
