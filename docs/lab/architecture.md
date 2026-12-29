# Architecture

Ports and adapters. Every domain is a self-contained module with the same dependency spine.

## Request lifecycle

Inbound transport resolves to an endpoint or listener, which delegates to a usecase following the [domain spine](#domain-structure).

## Domain wiring

Each domain exposes one composition root in `<domain>.go` — it builds dependencies and hands the router to the endpoint, which registers its own routes. No wiring happens in usecases. Cross-domain read assembly lives in the same file.

Source: [internal/ticket/ticket.go](https://github.com/charmingruby/lab/blob/main/internal/ticket/ticket.go)

## Where code lives

- `cmd/api/main.go` — boots server, mounts domains, starts listening.
- `api/<module>/` — self-contained Hurl scenarios for the module’s HTTP API; see [Executable API documentation](api.md).
- `config/` — typed application configuration loaded from the environment at boot.
- `internal/<domain>/` — one ports-and-adapters module per bounded context.
  - `<domain>.go` — composition root (wires everything, including cross-domain read assembly)
  - `http/endpoint/` — request DTO + handler + versioned route registration (in `New`)
  - `usecase/` — [`usecase.go` for shared dependencies and one file per business action](./coding-patterns.md#3-usecase)
  - `model/` — entities, invariants, state changes
  - `event/` — module-owned versioned event contracts, outside `delivery/`; contracts used by two or more domains live in `internal/shared/event/`. Shape owned by [messaging.md](./messaging.md#event-contracts).
  - `repository/` — the golden source, concrete (no interface). Queries are prepared once in the constructor and executed through the store's helpers (for SQL, `postgrex.One`, `Many`, `Exec`, `ExecReturning`).
  - `client/` — outbound ports this domain consumes. Shape owned by [external-integrations.md](./external-integrations.md). Never hosts exposed reads — those live in `public/`.
  - `public/` — concrete readers for other domains. Shape owned by [cross-module-reads.md](./cross-module-reads.md).
- `internal/shared/` — shared domain language: domain types, typed errors, and ports + adapters used by two or more domains. See the directory for the current set.
- [Erebor](https://github.com/charmingruby/erebor) — independent library supplying reusable infrastructure through public packages, including HTTP, validation, logging, environment loading, and PostgreSQL helpers. Missing capabilities must be added and published there, not implemented inside Lab. Consumption and ownership: [platform.md](./platform.md).
- `pkg/` — reserved for code exposed to the outside world.

## Cross-domain communication

Domains never import each other's `usecase`, `repository`, or `model` packages. The producer exposes a concrete reader in `public/`; the consumer declares its own port interface, satisfied implicitly.

Full rule + example: [cross-module-reads.md](./cross-module-reads.md).

## Error flow

Usecases map domain outcomes to typed errors from `internal/shared/customerr` and wrap infrastructure failures there. HTTP endpoints send failures through `customerr.HandleHTTPErr`, which owns the HTTP status and response envelope. If a new status is required, extend that shared mapping. Keep HTTP status selection out of individual handlers and usecases.

Source: [internal/shared/customerr/customerr.go](https://github.com/charmingruby/lab/blob/main/internal/shared/customerr/customerr.go), [internal/shared/customerr/httperr.go](https://github.com/charmingruby/lab/blob/main/internal/shared/customerr/httperr.go)

## Validation boundaries

Payload validation happens **only at the receiving edge**: HTTP endpoints, inbound listeners, gRPC handlers, or equivalent application entry points. Parse/decode there and check required fields, missing/empty values, types, and structural/format constraints before mapping the payload to usecase input. Use Erebor's transport/validation helpers where available.

Do not duplicate payload guards in usecases, models, or repositories, or add validation tags to usecase inputs for that purpose. Each receiving boundary is responsible for satisfying the input contract; another protocol must validate its own payload rather than relying on HTTP validation.

Business validation is different: existence, conflicts, permissions, allowed domain values, state transitions, and other domain invariants stay in the usecase/model. For example, a missing `priority` is rejected at the edge, while an unsupported business priority is rejected by the domain. Configuration validation remains a boot-time concern, not payload validation.

## Transaction safety

Writes that must be atomic run through `TransactionManager.Transact`, which opens the transaction with `postgrex.RunInTx` and rebuilds every repository over the `*sqlx.Tx` before invoking the callback. That covers multi-repo writes and single-aggregate read-modify-write (e.g. load → transition → save). Blind single-repo inserts with no prior read need no explicit transaction.

Source: [internal/ticket/repository/transaction_manager.go](https://github.com/charmingruby/lab/blob/main/internal/ticket/repository/transaction_manager.go)

## Domain structure

A domain is a **ports and adapters** module in `internal/<domain>`.

```
endpoint → usecase → repository (concrete golden source)
                   → client (port) → adapter
                   → model
```

### Delivery mechanism layout

Count inbound mechanisms to decide when to introduce `delivery/`. Move every mechanism under it once the domain has two or more.

| Fulfillment module receives | Handler directories under `internal/fulfillment/` |
| --- | --- |
| HTTP, with or without an outbound publisher | `http/` |
| Only the `order_created_v1` event | `listener/on_order_created_v1/` |
| HTTP and the `order_created_v1` event | `delivery/http/` and `delivery/listener/on_order_created_v1/` |

Each mechanism gets its own directory, such as `delivery/grpc/`. Keep listener packages directly under `listener/`.

Transport handlers and their DTOs/protos live in their mechanism folder and are wired in `<domain>/<domain>.go`. Event contracts are the exception: they stay at the module root in `event/`, or in `internal/shared/event/` when shared across domains, never inside `delivery/` or `listener/`.

Inbound consumers are called **listeners** and are registered in `main`, one goroutine per topic. Shape and rules: [messaging.md](./messaging.md).

## Related

- [Glossary](./glossary.md) — domain terms with source file links
- [Infrastructure: Erebor](./platform.md) — library consumption, stores, observability, config, and ownership
- [Coding patterns](./coding-patterns.md) — complete implementation reference per layer
- [External integrations](./external-integrations.md) — storage, email, cache, third-party APIs
- [Messaging](./messaging.md) — event contracts, publishers, listeners, wiring in `main`
- [Versioning](./versioning.md) — endpoint-level versioning
