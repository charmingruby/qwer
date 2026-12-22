# Testing

Run focused tests for the affected package and cover behavior changed by the PR.
For changes to an exported API, verify the caller-visible result, including
relevant errors or side effects. Follow the package's existing test setup.

From the Erebor checkout, run `task test` for the race-enabled test suite and
`task lint` for formatting and lint checks. Review formatting changes before
committing. Report checks blocked by missing dependencies or tools.

When a change is needed by Lab, verify the consumer against the published
version before updating its pinned dependency.
