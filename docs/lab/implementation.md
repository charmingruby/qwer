# Lab implementation rules

Read this entire guide for every implementation task, regardless of affected layer. It is the single source for baseline conventions. `lab-docs` adds specialized guides using mandatory, cumulative triggers; examples are separate. All applicable project instructions and policy still govern. Reference-domain paths describe the Lab example, not required domains in the active service.

## Principles

Use ports and adapters and add only the structure the behavior needs. Apply the active project's explicit instructions and policy where they govern. Architectural rules are requirements. Taste describes defaults. If instructions conflict over expected behavior or an architectural boundary, resolve the conflict before editing the affected code. Get explicit approval before departing from a required boundary.

### Architectural rules

1. Route inbound and public entry points through a usecase. The usecase owns business validation, transaction boundaries, and application error mapping.
2. Use the producer's public reader for cross-domain reads. The consumer owns the port and must not import the producer's internals.
3. Use a concrete repository for the system of record. Use consumer-owned ports for outbound integrations and cross-domain reads. Keep outbound dependencies in `client/` and exposed readers in `public/`.
4. Validate payload shape at the receiving edge. Apply business validation and invariants in the usecase or model. See [Validation boundaries](#validation-boundaries).

### Taste

- Complexity belongs at the adapter boundary. Usecases stay pure, endpoints stay thin.
- Prefer inferred types where clear and use concrete types when the contract has a known shape.
- Comments describe how a thing is used, and move when the code moves. Use them mostly to describe functions, not to annotate every line of behavior.

### When in doubt

Use the active service's code to find an existing shape that follows these rules. Consult [Examples](examples.md) via the skill's triggers if the shape is unclear. Where the rules leave a choice, use the least new structure.

## Project policy

Read root `lab.yml` if present. It declares project-specific settings.

### Test flags

The boolean test flags are `usecase`, `delivery`, and `repository`. When a layer is enabled, add or update focused tests there for changed behavior that the layer owns. Reuse existing coverage when it already proves the outcome. When a layer is disabled, skip adding or updating tests dedicated to that layer unless the task explicitly requests them. Keep running the existing tests required to verify the change.

If the manifest or its `testing` section is absent, follow the project's documented test policy and the applicable QWER conventions. A declared `testing` section must provide all three flags. If a flag is missing or its value is invalid, report the problem and follow the documented policy for that layer.

## Testing

### Required coverage and placement

| Flag | Behavior to verify | Placement |
| --- | --- | --- |
| `usecase` | Business outcomes, relevant failure paths, state changes, and observable effects of transactions. | `usecase/<action>_test.go` |
| `delivery` | Input parsing and validation, response and error mapping, and observable effects specific to the transport. | `http/endpoint/<action>_v<n>_test.go`, or beside the gRPC handler or listener |
| `repository` | Mapping, queries, or database guarantees whose behavior is exercised directly through the repository. | `repository/<aggregate>_repository_test.go` |

A usecase or delivery test can use PostgreSQL and assert persisted state even when `repository` is `false`. Choose the layer that exposes the behavior directly.

A publishing endpoint must prove publication when that is part of its contract. Listener tests cover the event mapping and relevant failure, skip, or idempotency behavior. Broker-specific decoding and ack/redelivery belong at the adapter boundary.

When a module uses multiple inbound mechanisms, put the transport paths under `delivery/`. Keep test setup beside the tests that use it. Keep tests in the responsible package. Avoid tests at the module root and direct tests of composition files. Put model-only tests beside the model and keep them free of infrastructure. The manifest flags govern usecase, delivery, and repository tests.

### Test conventions

- Use real implementations. External integrations use a local or sandboxed provider or a stateful in-memory fake as described in [external integrations](external-integrations.md#testing-an-integration).
- Use table-driven cases with one behavior per row and a fresh stack per case. Tests that exercise persistence use a real, isolated golden source. Prepare any prior state through the real stack.
- Assert an observable outcome, such as a result, typed error, persisted effect, or publication. Exercise transaction behavior through the effect the transaction protects.
- Synchronize concurrent tests on observable events. A test that depends on `time.Sleep` to pass hides a race.

### Verification

- Run the relevant existing and changed tests. For a focused check, use `go test ./internal/<domain>/... -run TestName -race` with a real golden source where required.
- Run `task lint` and inspect any formatting changes. Follow any additional verification commands in the repository instructions.

### Executable HTTP calls

Document exposed HTTP operations as individual calls under `api/<module>/`. Follow [Executable API documentation](api.md) for layout, variables, and execution.

## Common rules

### Readability

- Separate logical steps with a blank line: setup, validation, domain work, persistence/publishing, and response/return. This applies to constructors, handlers, usecases, adapters, and tests.
- Keep an operation and its immediate error check together (`value, err := ...` followed by `if err != nil`). After that error-handling block, add a blank line before the next logical step or final return.
- Keep tightly related assignments together; do not put a blank line after every statement. Prefer whitespace over comments that merely label each step.

### Constructors

- Trust injected dependencies. Do not add `nil` guards for usecases, repositories, publishers, clients, or other dependencies; the composition root owns correct wiring.
- A constructor that only assigns dependencies returns `*Type`, not `(*Type, error)`. Return an error only for genuinely fallible initialization, such as preparing database statements or opening a connection.
- This does not remove domain-invariant validation in model constructors or validation of external input and configuration.

## Model

Constructor, invariants, state changes as explicit methods.

- ✅ Domain entities and their invariants live in `model/`, not `repository/`. Reusable pure business rules belong to the owning model or, when genuinely shared by multiple domains, a domain-specific package under `internal/shared/`.
- ✅ Give each entity its own file with its constructor and methods. For example, keep `Ticket`, `NewTicket`, and `Assign` in `model/ticket.go`.
- ✅ Constructor returns `(*Model, error)` when there are invariants to hold; plain `*Model` otherwise.
- ✅ Invalid state returns a package-level `var Err...`, not a string.
- ✅ State changes are methods named as verbs (`Assign`, `Resolve`).
- ✅ Legitimate values are typed constants with `Valid()`.
- ✅ Fields may be mutated directly, but only inside `core.Model.Touch` so `UpdatedAt` stays correct.
- ✅ On the model, give every exported field a tag or explicit exclusion (`-`) for each format that uses it, such as `json`, `bson`, or `db`. Include fields from embedded models and follow each codec's rules for names, options, and nesting.
- ✅ Reuse the tagged model wherever the field shape and semantics match. Use a separate DTO, projection, or storage type only when the contract needs a different shape, field types, or exposure rules that the model's tags cannot express. Keep versioned event contracts under the [messaging rules](messaging.md#event-contracts).

## Repository

The golden source in `internal/<domain>/repository/`. No interface, no subpackage per provider.

- ✅ Name the concrete type `<Entity>Repository`, its constructor `New<Entity>Repository`, and its file `<entity>_repository.go`. Use the aggregate name when it is the unit of persistence. A repository with an independent responsibility may use a name that describes that responsibility. Name methods by business meaning.
- ✅ The repository imports exactly one Erebor store toolkit (currently `github.com/charmingruby/erebor/store/postgrex`); the golden source stays concrete.
- ✅ Declare each prepared query name as a Go constant. Reference the same constant as the key in the repository's `map[string]string` and in the execution call. Put the SQL in the map values and prepare the map in the constructor.
- ✅ The constructor takes the store's querier (for SQL, `postgrex.Querier`), so the same repository works over a pool or a transaction.
- ✅ Methods delegate to the store helpers (for SQL, `postgrex.One[T]`, `Many[T]`, `Exec`, `ExecReturning`).
- ✅ All methods take `context.Context` first and return the model or count.
- ✅ Map full records directly to the tagged model when the stored shape matches it. See [model rules](#model).
- ✅ Not-found returns `(nil, nil)`.
- ❌ No interface for the golden source — usecases take the concrete repository.
- ❌ No per-method timeout boilerplate — the helpers already bound reads and writes.
- ❌ No repository interface for a second database — a new system of record means a toolkit in Erebor plus a new concrete repository in Lab.

## Usecase

Create `usecase/usecase.go` for the concrete `Usecase` struct and its `New` constructor. Give each business operation its own file beside it, such as `create_ticket.go` or `assign_ticket.go`.

- ✅ Keep each usecase self-contained: its input and output contracts and operation-specific orchestration live in its own file. When a struct is needed, name it `<Verb><Resource>Input` / `<Verb><Resource>Output`.
- ✅ Prefer a direct scalar parameter or return (`string`, `int`, `bool`, etc.) when only one value is needed. A model can be returned directly or included in an output without copying its fields. An input alias to a model input is valid when both are exactly the same contract (see `CreateTicketInput`). The reference's existing operation-specific one-field structs remain valid; the [usecase examples](examples.md#usecase) show the preferred scalar form for new operations.
- ❌ No generic input/output DTOs or shared helper files for usecase flows. Keep operation-specific steps in the operation; put reusable business rules in the owning model or shared domain package, not a workflow helper. This does not replace the established transaction manager, repositories, clients, or error mapping.
- ❌ No repeated payload validation (required/empty fields, structural or format checks) or payload validation tags on inputs. The receiving edge owns these; business validation remains here and in the model. See [validation boundaries](#validation-boundaries).
- ✅ Infra failures wrap as internal errors with `customerr.Internal(message, err)`.
- ✅ Domain outcomes map: missing → `NotFound`, duplicate → `Conflict`, invalid → `Validation`.
- ✅ Atomic writes (multi-repo or read-modify-write) go through the transaction manager. See [Transaction safety](#transaction-safety).
- ✅ One `*Usecase` built with `New(...)`, shared by endpoints and public readers.
- ✅ Best-effort side effects (e.g. notifier) stay outside the transaction and never fail the usecase — log and continue. Best-effort describes failure handling, not asynchronous execution. If you write a test for the failure path, use the `memory.go` fake, see [Testing](#testing).
- ❌ No interface on the usecase — a single implementation needs no port.
- ✅ Endpoints/listeners map inbound DTOs to usecase inputs. Usecases may construct outbound events using contract types from the module's root `event/` or `internal/shared/event/`, never from a delivery or usecase package. Contract ownership: [messaging.md](messaging.md#event-contracts).
- ❌ No raw storage handle — the concrete repository only.

## Endpoint

One delivery mechanism. Parse the request, call the use case, write the response. Route registration lives here too, in `New` — paths, verbs, and per-route middlewares stay next to the handlers they mount.

- ✅ Each endpoint owns its request and response DTOs (when applicable), declared beside its handler in its own file. Name them for the operation/resource and version, such as `<Action>V<N>Request` and `<Action>V<N>Response`; the reference read endpoint also uses `TicketV1Response` in `get_ticket_v1.go`. Add validation tags to body request DTOs. Empty responses and requests without bodies do not need artificial DTOs.
- ✅ Keep parsing, validation, input mapping, the usecase call, and response mapping in the handler.
- ❌ No shared endpoint DTOs, anonymous request/response structs, or shared helper files for endpoint-specific flows. Use existing reusable Erebor transport helpers and the established error mapping; keep route registration in `endpoint.go`.
- ✅ Validate payload presence, required/non-empty fields, and structure/format only at this edge, through Erebor helpers, before mapping to usecase input. Do not move business rules into DTO validation. See [validation boundaries](#validation-boundaries).
- ✅ Setters answer "created", reads answer "ok".
- ✅ Every application error goes to `customerr.HandleHTTPErr` (typed errors map to statuses per [Error flow](#error-flow); missing path params use `httpx.WriteBadRequest`).
- ✅ Path params via Erebor's `httpx.GetPathParam`.
- ✅ Group routes per aggregate under their API version in `New(r chi.Router, uc *usecase.Usecase)` (e.g. `/v1/...`); see [versioning.md](versioning.md).
- ❌ No business logic or repository access in the endpoint. ❌ Don't hand-roll decode/validate.

## Wiring

`main` starts and stops the process and owns shared resources such as the database and transport servers. Each domain's `<domain>.go` constructs its repositories, transaction manager, adapters, and usecase. It passes that usecase to the domain's inbound handlers or public readers.

| Entry point | Where to configure it |
| --- | --- |
| HTTP | `main` creates the server and passes its router to the domain. `http/endpoint/endpoint.go` groups routes by version and binds verbs, handlers, and route middleware. |
| gRPC | `main` owns the gRPC server. The domain wires a handler backed by its usecase and registers the service before the server starts. Keep request mapping in the gRPC handler package. |
| Queue consumer | The domain returns its listeners. `main` connects each topic to the matching `Handle` and starts consumption under the process context. See the [listener registration](messaging.md#wiring-in-main). |
| Cross-domain read | The producer's composition root constructs its public reader. The consumer takes it through its own port. See [cross-domain reads](cross-module-reads.md). |

- ✅ One composition root per module, with constructors for its transports and public readers as needed.
- ✅ Concrete repository + client adapters wired here.
- ❌ No wiring in usecases — declarative, top-down.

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
