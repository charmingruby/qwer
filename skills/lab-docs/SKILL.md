---
name: lab-docs
description: Load Lab documentation using a mandatory implementation guide and cumulative evidence-based triggers. Use for implementation guidance, architecture questions, onboarding, and understanding code; lab-impl owns behavior changes.
---

# Lab documentation

Use bundled `references/lab/` guides. Do not fetch GitHub replacements for installed guides. Report missing required references rather than silently mixing revisions. Discover local domains and paths from the active repository; examples do not imply those domains exist locally.

## Implementation reading procedure

1. Read [Implementation](references/lab/implementation.md) **in full for every implementation**, regardless of changed layers. It includes principles, project policy, tests, common rules, all five layer rules, validation boundaries, error flow, and transaction safety. Apply the active repository's instructions and manifest. Never decide whether principles or an individual baseline layer is worth loading.
2. Trace the affected behavior through its entry points, domain work, persistence, dependencies, and tests. Evaluate **every row** below against the task, that path, and the planned change. Classify each trigger as present, absent, or unresolved. Load the full named guide/section for every present or unresolved trigger before editing; combine all matches. Absence must come from inspected scope, not merely missing keywords in the prompt.
3. Reevaluate every trigger when scope changes and against the final diff, including tests, contracts, and wiring. Load newly required readings and review affected changes before handoff. Required coverage and checks still apply. Do not follow unrelated links recursively or load the index routinely.

| Trigger in the affected behavior or change | Required additional reading |
| --- | --- |
| Module boundaries, directories, composition, dependency wiring, or inbound mechanisms are added/changed | [Architecture](references/lab/architecture.md) |
| Events/contracts, publishing, consumption, listeners, or broker behavior are added/changed | [Messaging](references/lab/messaging.md) |
| A domain reads another domain's data, or changes that read/port/public reader | [Cross-module reads](references/lab/cross-module-reads.md) |
| An outbound provider, adapter, integration port, or its stateful test fake is added/changed | [External integrations](references/lab/external-integrations.md) |
| An exposed request/response, event schema, version, or other caller-facing contract is added/changed | [Versioning](references/lab/versioning.md) |
| An exposed HTTP operation, route, request, response, or status is added/changed | [API documentation](references/lab/api.md) |
| Infrastructure/configuration, an Erebor dependency/API, or a capability missing from the pinned library is added/changed/needed | [Platform](references/lab/platform.md), then the pinned library API |
| A structure/layer is created without an equivalent already available in context, local code does not resolve its shape, or application is uncertain | Complete corresponding sections of [Examples](references/lab/examples.md): Model, Repository, Usecase, Endpoint, Wiring, Module layout, Tests for a feature, or Project manifest |
| Atomic writes/read-modify-write or transaction handling is added/changed | [Repository examples](references/lab/examples.md#repository) and [Usecase examples](references/lab/examples.md#usecase) |
| An HTTP request/response contract is added/changed | [Endpoint examples](references/lab/examples.md#endpoint) and [Usecase examples](references/lab/examples.md#usecase) |
| A domain term has an unknown or ambiguous meaning | [Glossary](references/lab/glossary.md) |

For the structure/uncertainty trigger, select all matching example sections by responsibility: entity → Model; persistence → Repository; business operation → Usecase; HTTP handler/routes → Endpoint; dependency assembly → Wiring; directories/transports → Module layout; test setup → Tests for a feature; manifest → Project manifest. If responsibility cannot be resolved, read Examples in full. Non-HTTP contract shapes come from the already-triggered Messaging or Architecture guide; unresolved contract types require both Versioning and Architecture.

## Questions and reuse

For a documentation-only question, open the governing implementation section or matched specialized guide; inspect service code when asked how it applies there. Use the [index](references/lab/README.md) only when the question is not covered above. If scope remains unclear, broaden reading rather than guessing.

Reuse loaded guidance only while its content remains available and its source revision and applicability are unchanged. Reread after source changes, context loss, or uncertainty; reevaluate triggers for each task even when guides are reused. Batch independent reads. Apply the guidance within `lab-impl` without a separate documentation report or repeated handoff reads. Answers cite relevant guides/code and identify service-specific decisions or discrepancies.
