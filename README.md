# qwer

Shared engineering guides and agent skills. Guides are grouped by the standard they describe.

## Lab

- [Lab guides](docs/lab/README.md)
- [lab-impl](skills/lab-impl/SKILL.md)

For Codex, clone qwer and link the skill directory into the service's
`.agents/skills/` directory. Run these commands from the service checkout
and replace the path with your qwer checkout.

```sh
mkdir -p .agents/skills
ln -s /absolute/path/to/qwer/skills/lab-impl .agents/skills/lab-impl
```

Keep this machine-specific link local to your checkout. The service's
`AGENTS.md` lists its applicable skills and points to shared guidance.
