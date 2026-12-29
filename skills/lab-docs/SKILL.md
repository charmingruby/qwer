---
name: lab-docs
description: Load Lab conventions on demand for implementation, architecture questions, onboarding, or understanding code. Owns guide selection and scoped reading; use lab-impl to implement changes.
---

# Lab documentation

Use bundled `references/lab/` guides. Do not fetch GitHub copies of installed guides. If a required bundled reference is missing, report it rather than silently substituting another revision.

1. Establish the question or implementation scope and applicable repository instructions. Discover service-specific paths from current code; reference examples do not imply local domains exist.
2. For a documentation question, open only the governing sections from the map below. For implementation, read [project policy](references/lab/project-policy.md), [principles](references/lab/principles.md), [testing](references/lab/testing.md), [common rules](references/lab/patterns/common.md), and every affected layer's complete rules: [model](references/lab/patterns/model.md), [repository](references/lab/patterns/repository.md), [usecase](references/lab/patterns/usecase.md), [endpoint](references/lab/patterns/endpoint.md), [wiring](references/lab/patterns/wiring.md). Apply the active project's manifest and documented authority/supersession rules.
3. Add readings for affected concerns below. Read applicable linked rules, without following unrelated links recursively. Open layer examples when introducing an unfamiliar structure, local code does not resolve the shape, or application is uncertain. Expand readings before editing newly affected layers/concerns. Use the [guide index](references/lab/README.md) only when the map does not cover the question.
4. Reuse available guidance while its source revision and applicability are unchanged. Reopen after source changes, context loss, or uncertainty. Batch independent reads; do not reload guides just to hand off between skills.
5. In answers, cite the relevant loaded guides/code and identify service-specific decisions or discrepancies. During implementation, apply the loaded rules directly within `lab-impl`; no separate documentation report is required. This skill selects documentation; `lab-impl` owns implementation and verification.

## Concern map

| Concern | Read |
| --- | --- |
| Boundaries/layout/wiring | [Architecture](references/lab/architecture.md), [layout](references/lab/patterns/layout.md) |
| Atomic writes/read-modify-write | [Transaction safety](references/lab/architecture.md#transaction-safety) |
| Validation/error mapping | [Validation](references/lab/architecture.md#validation-boundaries), [errors](references/lab/architecture.md#error-flow) |
| Cross-domain reads | [Cross-module reads](references/lab/cross-module-reads.md) |
| Events/publishers/listeners | [Messaging](references/lab/messaging.md); layout for added transports |
| Caller-facing contracts | [Versioning](references/lab/versioning.md) |
| Providers/integration fakes | [External integrations](references/lab/external-integrations.md) |
| Infrastructure | [Erebor checklist](references/lab/platform.md#capability-checklist) and pinned APIs |
| HTTP operations/API requests | [API documentation](references/lab/api.md); discover the service's actual request directory |
| Unfamiliar test setup | [Reference tests](references/lab/patterns/testing.md) and adjacent service tests |
| Terminology/ownership/config | [Glossary](references/lab/glossary.md), [platform](references/lab/platform.md) |
