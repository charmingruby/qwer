---
name: qwer-update
description: Refresh all locally installed qwer skills for Codex and OpenCode from the latest qwer main branch. Use when asked to update qwer skills or after publishing changes to qwer skills or shared guides on main.
---

# Update qwer skills

Run the installer against the latest `main` branch:

```sh
npx skills add https://github.com/charmingruby/qwer/tree/main --skill '*' --agent codex opencode --global --yes
```

This reinstalls all qwer skills and replaces older global copies with the
versions from `main`. The installer uses existing Git credentials for the
private repository. Check the exit status and report which skills were
installed or any error that prevented the refresh.
