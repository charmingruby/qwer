# qwer

Shared engineering guides and agent skills. Guides are grouped by the standard they describe.

## Lab

- [Lab guides](docs/lab/README.md)
- [lab-impl](skills/lab-impl/SKILL.md)

## Install all skills

Run the installer directly from GitHub to install every qwer skill globally for
Codex and OpenCode.

```sh
curl -fsSL https://raw.githubusercontent.com/charmingruby/qwer/main/install.sh | sh
```

To choose which agents receive the skills, pass their IDs after `sh -s --`.

```sh
curl -fsSL https://raw.githubusercontent.com/charmingruby/qwer/main/install.sh | sh -s -- codex opencode claude-code
```
