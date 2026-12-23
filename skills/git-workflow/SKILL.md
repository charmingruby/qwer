---
name: git-workflow
description: Follow repository conventions when drafting GitHub issues and pull requests, naming branches, or writing Conventional Commits.
---

# Git workflow

Write issue and pull request titles and bodies, branch names, and commit messages in English. Preserve literal identifiers, commands, and diagnostic output.

1. Identify the target repository and read its applicable `AGENTS.md` and contribution guidance. Use its artifact formats and repository-specific conventions. Consult the [shared workflow guide](references/workflow.md) for naming and formatting defaults.
2. For an issue, inspect `.github/ISSUE_TEMPLATE/` and use the applicable local form or Markdown template. Preserve its headings, field order, and required fields. For a pull request, use the applicable repository PR template and base the summary and verification on the actual diff and checks. When there is no local template, use the shared guide. Flag missing required information and leave unsupported claims out.
3. Reuse an existing issue, branch, or PR when it already serves the requested change. For a new branch or PR, classify the primary change. Classify each commit by the changes it contains. Include a known issue number where the repository format calls for it.
4. Prepare the requested artifact. Create or rename branches, commit, push, or publish only when the user's request authorizes the action.
