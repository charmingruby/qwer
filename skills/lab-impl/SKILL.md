---
name: lab-impl
description: Implement domain features using the active repository's documented architecture and conventions. Use for new domain behavior, business-rule changes, and domain bug fixes requiring implementation, tests, and verification; not for documentation-only or formatting changes.
---

# Lab implementation

This skill owns the workflow; the active repository supplies language, boundaries, layout, and commands. Check the repository and scope for each task. Reuse guidance only while its content is available and its source revision and applicability are unchanged. Reread after source changes, context loss, or uncertainty.

## Workflow

1. **Define behavior.** Read applicable repository instructions and product records. Identify inputs, outcomes, failures, and compatibility constraints. Resolve uncertainties affecting observable behavior before coding; otherwise state a narrow assumption.
2. **Load conventions before planning.** Read root `lab.yml` and apply [project policy](references/lab/project-policy.md). Read [principles](references/lab/principles.md), [testing](references/lab/testing.md), and [common rules](references/lab/patterns/common.md). Read all rules for affected layers: [model](references/lab/patterns/model.md), [repository](references/lab/patterns/repository.md), [usecase](references/lab/patterns/usecase.md), [endpoint](references/lab/patterns/endpoint.md), and [wiring](references/lab/patterns/wiring.md).

   Use the [reading map](references/lab/README.md#task-reading-map) for concern-specific guidance. Read governing sections and applicable linked rules, without following unrelated links recursively. Open examples when introducing an unfamiliar structure, local code does not resolve the shape, or application is uncertain. Expand readings before editing newly affected layers or concerns; trace the path first when scope is unclear.

   Apply documented authority and supersession rules. Ask before implementing affected behavior or boundaries when guidance is missing or conflicting. Obtain approval for departures from required boundaries.
3. **Trace the path.** Discover affected domains, entry points, adjacent tests, and commands from the current repository. Reference examples do not imply that a ticket domain exists in the active project. Inspect affected code, dependencies, assembly, tests, and working-tree state. Preserve unrelated work. Existing code is implementation evidence, not an override for explicit rules; surface disagreements affecting the change. Locate symbols before broad reads, batch independent targeted reads, and retain concise successful output plus relevant failure diagnostics. Identify only necessary files, including assembly for new behavior.
4. **Implement the smallest change.** Follow dependency direction, naming, error mapping, transactions, and assembly conventions. Check helper signatures before reuse. Add only required structure; exclude adjacent refactors. Resolve service references and commands from current repository sources; report missing references rather than inventing replacements.
5. **Prove behavior.** Add or update focused tests in enabled layers for owned behavior, relevant failure paths, and persisted effects. Check existing coverage first. Skip dedicated tests in disabled layers unless requested. Include a regression case for a bug in an enabled layer when applicable. Follow documented isolation and dependency conventions.
6. **Verify and inspect.** Discover commands from repository instructions and executable configuration. Run relevant tests and required checks; inspect formatting changes. Broaden testing when required by guidance or shared-code impact. Reuse successful checks only while later changes have not invalidated them. Report missing tools or infrastructure as blockers. Review the final diff against requested behavior and all affected rules, loading newly affected rules before handoff. For model or consumer changes, including mirrored structs, apply the complete [model rules](references/lab/patterns/model.md#1-model), including per-entity files, consumer formats/tags, and model reuse.

## HTTP API documentation

For exposed HTTP changes, follow [Executable API documentation](references/lab/api.md): one request per operation in `api/<module>/*.hurl`, variables inside each file, no setup calls, response captures, or test scenarios. Run `hurlfmt --check` and exercise the affected call when the service is available.

## Documentation and handoff

Update affected durable docs for behavior or caller-facing contract changes. Shared convention changes belong in qwer; service-specific rules belong in the service. Record architectural decisions only when needed. Keep plans and scratch notes outside the worktree.

Report outcome, important paths, verification, and limitations. Commit or push only when requested.
