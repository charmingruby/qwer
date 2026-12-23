# Git workflow conventions

Use English for issue and pull request titles and bodies, branch names, and commit messages. Follow the target repository's templates and contribution guidance for local details.

## Issues

Use a plain-language title that names the desired outcome or observed problem. Choose the closest repository template and fill its fields in order. These sections are defaults when the repository has no template.

| Issue kind | Sections | Typical change types |
| --- | --- | --- |
| Bug report | Current behavior, expected behavior, steps to reproduce. Include version, environment, and logs when relevant. | `fix` |
| Feature request | Context, desired outcome, acceptance criteria. | `feat`, `perf` |
| Engineering task | Context, proposed change, verification. | `docs`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert` |

## Branches

Use `<type>/<slug>` or `<type>/<issue-number>-<slug>` when a linked issue exists. Choose the type of the primary change and use a short lowercase English slug with hyphens. For example, use `feat/42-reassign-tickets` for issue #42 or `docs/update-ticket-guide` without an issue.

## Commits

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/). Write `<type>: <description>` or `<type>(<scope>): <description>`. Use a short imperative description without a final period. When helpful, use an existing module or component name as the scope, as in `feat(ticket): allow ticket reassignment`.

| Type | Use |
| --- | --- |
| `feat` | Add a capability or observable behavior. |
| `fix` | Correct unintended behavior. |
| `docs` | Change documentation or explanatory examples. |
| `refactor` | Restructure code while preserving behavior. |
| `perf` | Improve performance or resource use. |
| `test` | Change tests while preserving production behavior. |
| `build` | Change dependencies, build tooling, or packaging. |
| `ci` | Change CI pipelines or their configuration. |
| `chore` | Handle maintenance outside the other types. |
| `revert` | Undo a previous change and identify the reverted commit in the body. |

Use the type that describes each commit. For a breaking change, add `!` before the colon and a `BREAKING CHANGE:` footer that describes the impact and migration. Keep the regular type prefix in the branch name.

## Pull requests

Use a Conventional Commit title for the primary change so it can serve as a squash commit subject. Follow the repository template. If none exists, describe the change, record verification, and link the related issue if there is one. Use `Closes #42` when the PR fully resolves issue #42 and `Refs #42` when it is related or addresses only part of the issue.
