# qwer

Shared engineering guides and agent skills. Guides are grouped by the standard they describe.

## Lab

- [Lab guides](docs/lab/README.md)
- [lab-impl](skills/lab-impl/SKILL.md)

## Install all skills

Run the installer from the repository root to install every qwer skill globally
for Codex and OpenCode.

```sh
./install.sh
```

To choose which agents receive the skills, pass their IDs as arguments.

```sh
./install.sh codex opencode claude-code
```
