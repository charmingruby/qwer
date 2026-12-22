# Engineering principles


This template encodes a single idea: **ports and adapters, nothing else.** Every domain follows the same dependency spine, every layer has exactly one job, every file lives where the pattern says it lives. Do not introduce machinery because it looks architecturally impressive. Understand the real constraint, then fight for the smallest model that makes the correct behavior unsurprising.

Channel both "measure twice, cut once" and "yagni." Fight scope creep. Try to honor the dev's intent in both a minimal and realistic fashion.

The rest of this document is meant to help you navigate the codebase and make changes effectively. Think of these instructions less as "hard rules," more as "good defaults." The developer's preferences should be able to override anything here.

Use the terminology defined in [./glossary.md](./glossary.md).

## Architectural rules

1. **Never skip the usecase.** The usecase owns business validation, transaction boundaries, and error mapping. Skipping it means scattered logic, no transaction safety, and tests that cannot isolate behavior.
2. **Never import another domain's internals.** Use its `public` reader instead (the consumer declares its own interface). Cross-module imports create invisible coupling and make it impossible to change one domain without breaking another.
3. **Never add layers that do not exist.** The pattern is endpoint → usecase → repository (concrete golden source) + client ports → adapters. The golden source has no interface — postgres is effectively immutable. Only external integrations get a port, as an anti-corruption layer. Extra layers do not add safety; they add surface area for bugs. `client/` is outbound only; exposed reads live in `public/`.
4. **Validate payloads only at the edge.** Parsing, required fields, empty values, and structural/format checks belong at the receiving boundary (HTTP endpoint, listener, or equivalent), using Erebor helpers where available. Do not repeat these checks in usecases, models, or repositories. Business validation and domain invariants still belong in the usecase/model. See [validation boundaries](./architecture.md#validation-boundaries).

See [./architecture.md](./architecture.md) for delivery mechanisms, module boundaries, repositories, clients, and external integrations.

## Domain structure

Domains use a concrete golden source plus ports only for externals:

```
endpoint → usecase → repository (concrete golden source)
                   → client (port) → adapter
                   → model
```

Canonical spine — see [./architecture.md](./architecture.md#domain-structure).

Follow the test conventions in [./testing.md](./testing.md).

Each domain lives under `internal/<domain>/`. Shared domain language lives in `internal/shared/` (domain types and ports + adapters used by two or more domains — see the directory for the current set). Reusable infrastructure comes from [Erebor](https://github.com/charmingruby/erebor), an independent Go library consumed at a pinned published version. Anything infrastructure-like belongs in Erebor — never in Lab. Missing infrastructure or changes to it must be implemented and published in Erebor first, then consumed here. Do not recreate `internal/platform/`, copy library internals, or add re-export-only wrappers. Domain-facing ports/adapters, repositories, handlers, and application wiring stay in Lab. Application configuration lives in the root `config/` package and uses Erebor's environment loader. `pkg/` is reserved for code exposed to the outside world (e.g. public API contract).

## Taste

- Complexity belongs at the adapter boundary. Usecases stay pure, endpoints stay thin.
- Inferred types over annotations. `any` is the enemy.
- Comments describe how a thing is used, and move when the code moves. Use them mostly to describe functions, not to annotate every line of behavior.
- If a rule here fights the task in front of you, say so loudly and get a human sign-off before breaking it.

## When in doubt

1. Follow the pattern in the [reference ticket module](https://github.com/charmingruby/lab/tree/main/internal/ticket).
2. If `internal/ticket/` doesn't cover the case, pick the option that adds the least new structure.
