# Lab guides

The [Lab reference](https://github.com/charmingruby/lab) is the architectural source of truth. If these guides diverge from its ticket module, correct the guides rather than changing Lab to fit them.

## Task reading map

For implementation, read [project policy](project-policy.md), [principles](principles.md), [testing](testing.md), and [common rules](patterns/common.md). Load all affected layer rules from [Coding patterns](coding-patterns.md); open examples when the structure is unfamiliar or unclear. Expand readings before editing newly affected concerns.

| Concern | Additional guidance |
| --- | --- |
| Boundaries, layout, wiring | [Architecture](architecture.md), [module layout](patterns/layout.md) |
| Atomic writes/read-modify-write | [Transaction safety](architecture.md#transaction-safety) |
| Validation/error mapping | [Validation boundaries](architecture.md#validation-boundaries), [error flow](architecture.md#error-flow) |
| Cross-domain reads | [Cross-module reads](cross-module-reads.md) |
| Events, publishers, listeners | [Messaging](messaging.md); layout when adding a transport |
| Caller-facing contracts | [Versioning](versioning.md) |
| Providers/integration fakes | [External integrations](external-integrations.md) |
| Infrastructure | [Erebor checklist](platform.md#capability-checklist) and pinned APIs |
| HTTP operations | [API documentation](api.md) |
| Unfamiliar test setup | [Reference tests](patterns/testing.md) and adjacent tests |

Read governing sections and applicable linked rules, without following unrelated links recursively. This map does not waive coverage or required checks.

Other references: [glossary](glossary.md), [Erebor ownership/config](platform.md). For evaluating reading cost, use [context evaluation](context-evaluation.md), which is not routine implementation reading.
