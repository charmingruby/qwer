---
name: erebor-maintain
description: Implement or fix reusable infrastructure in Erebor. Use when changing an Erebor package, extending its public API, or adding a reusable provider integration.
---

# Erebor maintenance

1. Read Erebor's `AGENTS.md` and use the local [capability index](references/erebor/README.md) to find the package and APIs relevant to the task.
2. Check the package source, tests, and callers. Reuse existing helpers and preserve public behavior unless the task calls for a change.
3. Update the affected package docs and add focused tests for changed behavior. Run `task test` and `task lint` and report the results. Create or push a release tag only when requested.
