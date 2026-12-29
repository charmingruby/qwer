---
name: lab-impl
description: Implement domain features using the active repository's documented architecture and conventions. Use for new domain behavior, business-rule changes, and domain bug fixes requiring implementation, tests, and verification; not for documentation-only or formatting changes.
---

# Lab implementation

Deliver a focused behavior change using the repository's current documented architecture. This skill owns the procedure; the active repository supplies its language, boundaries, layout, and commands. Discover those sources on each invocation rather than carrying assumptions from an earlier architecture or feature.

## Workflow

1. **Define the behavior.** Identify the requested outcome, relevant inputs, success and failure cases, and compatibility constraints. Read applicable repository instructions and relevant product records. Resolve uncertainties that affect observable behavior before coding; otherwise state a narrow assumption and proceed.
2. **Load the applicable conventions.** Before planning, read the active repository's root `lab.yml` and apply the [project policy](references/lab/project-policy.md) for the relevant sections. Use the [Lab guide index](references/lab/README.md) to navigate.

   - For every implementation task, open [Coding patterns](references/lab/coding-patterns.md) and read the sections for the layers you expect to change. Read [Engineering principles](references/lab/principles.md) and [Testing](references/lab/testing.md). If the scope reaches another layer, read its coding pattern before editing it.
   - Open [Architecture](references/lab/architecture.md) for changes to module boundaries, layout, or wiring. Use [Cross-module reads](references/lab/cross-module-reads.md) when a domain reads another domain's data.
   - Open [Messaging](references/lab/messaging.md) for publishing, listeners, or event contracts, and [Versioning](references/lab/versioning.md) for caller-facing contract changes. Use [External integrations](references/lab/external-integrations.md) for provider integrations and the [Erebor capability checklist](references/lab/platform.md#capability-checklist) when the change needs infrastructure.

   Apply the repository's documented authority and supersession rules. If missing or conflicting guidance affects behavior or an architectural boundary, ask before implementing the affected part. Obtain approval for departures from required boundaries.
3. **Trace the existing path.** Inspect the affected behavior, dependencies, assembly, and tests using the architecture and terminology just established. Use existing code as implementation evidence, not as an override for explicit rules; surface disagreements that affect the change. Identify only the files that need changes, including assembly for new behavior. Inspect the working tree and preserve unrelated work.
4. **Implement the smallest change.** Follow the established dependency direction, naming, error mapping, transaction handling, and assembly conventions. Reuse existing helpers after checking their signatures. Introduce only the structure required by the requested behavior; keep adjacent refactors outside the change.
5. **Prove the behavior.** Add or update focused tests for changed behavior in enabled layers, including relevant failure paths and persisted effects. Use the layer that owns the behavior and check existing coverage before adding cases. Skip dedicated tests for disabled layers unless explicitly requested. For a bug fix, include a regression case in an enabled layer that exposes the failure, when one applies. Follow the repository's test isolation and dependency conventions rather than inventing a second testing strategy.
6. **Verify and inspect.** Discover verification commands in the current repository instructions and executable configuration. Run relevant tests and required project checks, inspecting any formatting changes. Run a broader suite when required by repository guidance or shared-code impact. Report missing tools or infrastructure as blockers, not successful checks. Review the final diff against the requested behavior and the [Lab coding patterns](references/lab/coding-patterns.md).

Resolve service references from the active repository. Discover current locations, helpers, and commands from repository sources; report missing references rather than inventing replacements.

When adding or changing domain entities, verify before handoff that each affected entity is defined in its own `model/<entity>.go` file. Split distinct entity definitions that share a file. See the [model rules](references/lab/coding-patterns.md#1-model).

When a change adds or modifies a model, introduces a consumer of a model, or adds a struct that mirrors one, check the [model rules](references/lab/coding-patterns.md#1-model) before handoff. Identify the formats that consume the affected model and verify that its exported fields, including fields from embedded models, have the required mappings or explicit exclusions. Fix missing tags on the model and reuse it wherever the field shape and semantics match.

## Documentation updates

If behavior or a caller-facing contract changes, update the affected durable documentation. Update the shared Lab guides in qwer when a Lab convention changes. Keep service-specific rules in the service repository. Record an architectural decision only when the change actually requires one; implementation plans and scratch notes stay outside the worktree.

Hand off with the outcome, the important changed paths, verification results, and remaining limitations. Commit or push only when requested.
