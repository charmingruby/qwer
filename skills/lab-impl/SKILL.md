---
name: lab-impl
description: Implement domain features using the active repository's documented architecture and conventions. Use for new domain behavior, business-rule changes, and domain bug fixes requiring implementation, tests, and verification; not for documentation-only or formatting changes.
---

# Lab implementation

## Workflow

1. **Define behavior.** Read applicable project instructions and product records. Identify inputs, outcomes, failure cases, and compatibility requirements.
2. **Load conventions and trace the path.** Read root `lab.yml` if present. Use `lab-docs` to load the implementation rules and evaluate additional readings against the affected behavior and planned changes. Locate the current code, dependencies, wiring, adjacent tests, and project commands. Inspect the working tree and preserve unrelated work. Use existing code to understand behavior and raise any conflicts with the rules.
3. **Implement the smallest change.** Apply the loaded rules and check helper signatures before reuse. Reevaluate readings with `lab-docs` if the scope expands.
4. **Prove behavior.** Follow the task's test policy and reuse existing coverage where it proves the outcome. Add or update focused tests for changed outcomes, relevant failures, and persisted effects in the enabled layers. Include a regression case for bug fixes when applicable.
5. **Verify and review.** Run relevant tests and required project checks. Broaden testing when project rules or shared-code changes call for it. Inspect formatter changes and report tooling or infrastructure blockers. Check the final diff against the requested behavior and use `lab-docs` to verify that all required readings have been applied.

## Documentation and handoff

Update affected durable docs for behavior or caller-facing contract changes. Shared convention changes belong in qwer; service-specific rules belong in the service. Record architectural decisions only when needed. Keep plans and scratch notes outside the worktree.

Report outcome, important paths, verification, and limitations. Commit or push only when requested.
