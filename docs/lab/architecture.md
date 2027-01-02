# Architecture

Ports and adapters. Every domain is a self-contained module with the same dependency spine.

## Request lifecycle

Inbound transport resolves to an endpoint or listener, which delegates to a usecase following the [domain spine](#domain-structure).

## Domain wiring

Each domain exposes one composition root in `<domain>.go` — it builds dependencies and hands the router to the endpoint, which registers its own routes. No wiring happens in usecases. Cross-domain read assembly lives in the same file.

Source: [internal/ticket/ticket.go](https://github.com/charmingruby/lab/blob/main/internal/ticket/ticket.go)

## Where code lives

- `cmd/api/main.go` — boots server, mounts domains, starts listening.
- `api/<module>/` — Hurl calls for the module’s HTTP API; see [Executable API documentation](api.md).
- `config/` — typed application configuration loaded from the environment at boot.
- `internal/<domain>/` — one ports-and-adapters module per bounded context.
  - `<domain>.go` — composition root (wires everything, including cross-domain read assembly)
  - `http/endpoint/` — request DTO + handler + versioned route registration (in `New`)
  - `usecase/` — [`usecase.go` for shared dependencies and one file per business action](implementation.md#usecase)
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

See [implementation rules](implementation.md#error-flow); this section is required for every implementation.

## Validation boundaries

See [implementation rules](implementation.md#validation-boundaries); this section is required for every implementation.

## Transaction safety

See [implementation rules](implementation.md#transaction-safety); this section is required for every implementation.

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
| Only MCP | `mcp/tool/` |
| HTTP and MCP | `delivery/http/` and `delivery/mcp/tool/` |

Each mechanism gets its own directory, such as `delivery/grpc/`. Keep listener packages directly under `listener/`.

Transport handlers and their DTOs/protos live in their mechanism folder and are wired in `<domain>/<domain>.go`. Event contracts are the exception: they stay at the module root in `event/`, or in `internal/shared/event/` when shared across domains, never inside `delivery/` or `listener/`.

Inbound consumers are called **listeners** and are registered in `main`, one goroutine per topic. Shape and rules: [messaging.md](./messaging.md).

### MCP tools

Keep transport setup in `mcp/mcp.go` and tool registration in `mcp/tool/tool.go`. The domain composition root passes its concrete usecase to the MCP adapter. The adapter calls `tool.New` with the MCP server and usecase, and `tool.New` registers each tool.

Give each tool one file named for its operation, such as `mcp/tool/create_account.go`. Keep its registration, handler, and input and output types together. The handler validates the tool arguments, maps them to the usecase input, calls the usecase, and maps the result to the tool output. Keep business rules and data access behind the usecase.

## Related

- [Glossary](./glossary.md) — domain terms with source file links
- [Infrastructure: Erebor](./platform.md) — library consumption, stores, observability, config, and ownership
- [Coding patterns](implementation.md) — complete implementation reference per layer
- [External integrations](./external-integrations.md) — storage, email, cache, third-party APIs
- [Messaging](./messaging.md) — event contracts, publishers, listeners, wiring in `main`
- [Versioning](./versioning.md) — endpoint-level versioning
