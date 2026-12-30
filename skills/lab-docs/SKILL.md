---
name: lab-docs
description: Load Lab documentation using a mandatory implementation guide and cumulative evidence-based triggers. Use for implementation guidance, architecture questions, onboarding, and understanding code; lab-impl owns behavior changes.
---

# Lab documentation

Use the guides bundled under `references/lab/`. Report missing required references. Resolve service paths in the active checkout. Ticket examples illustrate conventions for any domain.

## Implementation readings

1. Read [Implementation](references/lab/implementation.md) in full. Its baseline applies to every implementation.
2. Use the task, proposed changes, and affected code path to evaluate each row below. A dependency already in the path triggers its guide only when the row says it does, such as a cross-domain read. Load every matched guide before editing. For a section link, read from that heading up to the next heading of equal or higher level. A link to a file requires the full file. Read each required passage once per available revision.
3. If a trigger is unclear, inspect the matching code, tests, contracts, or wiring first. If it is still unclear whether that row applies, load its reading before editing. On scope changes and at final review, check new evidence against the table and load any newly required readings before changing or approving the affected code.

| Trigger in the affected behavior or change | Required additional reading |
| --- | --- |
| Module boundaries, directories, composition, dependency wiring, or inbound mechanisms are added/changed | [Architecture](references/lab/architecture.md) |
| Event schemas, publishing, consumption, listeners, or broker behavior are added or changed | [Messaging](references/lab/messaging.md) |
| A domain reads another domain's data, or changes that read/port/public reader | [Cross-module reads](references/lab/cross-module-reads.md) |
| An outbound provider, adapter, integration port, or its stateful test fake is added/changed | [External integrations](references/lab/external-integrations.md) |
| A caller-facing contract or version changes or is added, including HTTP, gRPC, and event schemas | [Versioning](references/lab/versioning.md) |
| An exposed HTTP operation, route, request, response, or status changes or is added, or its runnable request is edited | [API documentation](references/lab/api.md) |
| Infrastructure/configuration, an Erebor dependency/API, or a capability missing from the pinned library is added/changed/needed | [Platform](references/lab/platform.md), then the pinned library API |
| A structure is added or changed and the affected code has no equivalent that shows how to implement it | [Model](references/lab/examples.md#model) for entities, [Prepared query and read](references/lab/examples.md#prepared-query-and-read) for prepared SQL, [Usecase constructor](references/lab/examples.md#usecase-constructor) for dependencies, [Create usecase](references/lab/examples.md#create-usecase) for a write without a prior read, [Read usecase](references/lab/examples.md#read-usecase) for a read, [HTTP route registration](references/lab/examples.md#http-route-registration) for routes, [HTTP request and response](references/lab/examples.md#http-request-and-response) for handler mapping, [Wiring](references/lab/examples.md#wiring) for dependency assembly, [Module layout](references/lab/examples.md#module-layout) for directories or transports, [Tests](references/lab/examples.md#6-tests-for-a-feature) for test setup. Read all matching sections, or [all Examples](references/lab/examples.md) if responsibility is unresolved. |
| Atomic writes/read-modify-write or transaction handling is added/changed | [Repository transaction manager](references/lab/examples.md#repository-transaction-manager) and [Transactional usecase](references/lab/examples.md#transactional-usecase) |
| An HTTP request/response contract is added or changed | [HTTP request and response](references/lab/examples.md#http-request-and-response). Add [Create usecase](references/lab/examples.md#create-usecase) or [Read usecase](references/lab/examples.md#read-usecase) if its input or output also changes. For atomic operations, use the transaction row above. |
| A domain term has an unknown or ambiguous meaning | [Glossary](references/lab/glossary.md) |

## Questions and reuse

For documentation questions, read the applicable section of Implementation or the guide that owns the topic. Use the [index](references/lab/README.md) if the table does not cover it. Inspect current code when the question is about a specific service. Cite the relevant guide and code in the answer and distinguish conventions from observed behavior.

Reuse guidance while its content remains available and its revision is unchanged. Reevaluate triggers for each task. Open required passages again if the source changed or the text is no longer available. Share the same reading context with `lab-impl`.
