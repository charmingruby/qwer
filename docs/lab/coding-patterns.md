# Coding Patterns

Implementation reference for a domain feature. Rules below are the pattern; code blocks illustrate the shape for any `<domain>`. Mirror the shape, do not invent new shapes.

> **Module structure**: see [architecture.md](./architecture.md).

## Module layout

The [Ticket module](https://github.com/charmingruby/lab/tree/main/internal/ticket) is an HTTP-only domain. This tree shows the files involved in wiring the module, creating a ticket, and testing that flow.

```text
internal/ticket/
├── ticket.go
├── client/
│   ├── notifier.go
│   └── notifier/console.go
├── http/endpoint/
│   ├── endpoint.go
│   ├── create_ticket_v1.go
│   └── create_ticket_v1_test.go
├── model/ticket.go
├── public/ticket_reader.go
├── repository/
│   ├── ticket_repository.go
│   └── transaction_manager.go
└── usecase/
    ├── usecase.go
    ├── create_ticket.go
    ├── create_ticket_test.go
    ├── get_ticket.go
    └── assign_ticket.go
```

For ticket creation, `ticket.go` constructs dependencies, `usecase/usecase.go` receives them, and `http/endpoint/endpoint.go` registers the route. The request then goes through `create_ticket_v1.go`, `usecase/create_ticket.go`, and `TicketRepository.Create`. The use case calls `model.NewTicket` to enforce domain invariants before persisting the ticket.

### Adding a second inbound mechanism

A domain that already serves HTTP and starts consuming an event moves both transports under `delivery/`.

```text
internal/order/
├── delivery/
│   ├── http/endpoint/
│   └── listener/on_payment_confirmed_v1/
└── event/
```

The event contract stays in `event/`. Outbound publishing alone leaves the HTTP layout flat. See [delivery layout](./architecture.md#delivery-mechanism-layout) and [messaging](./messaging.md).

## Readability

- Separate logical steps with a blank line: setup, validation, domain work, persistence/publishing, and response/return. This applies to constructors, handlers, usecases, adapters, and tests.
- Keep an operation and its immediate error check together (`value, err := ...` followed by `if err != nil`). After that error-handling block, add a blank line before the next logical step or final return.
- Keep tightly related assignments together; do not put a blank line after every statement. Prefer whitespace over comments that merely label each step.

See the constructor in the [repository example](#2-repository-golden-source-concrete).

## Constructors

- Trust injected dependencies. Do not add `nil` guards for usecases, repositories, publishers, clients, or other dependencies; the composition root owns correct wiring.
- A constructor that only assigns dependencies returns `*Type`, not `(*Type, error)`. Return an error only for genuinely fallible initialization, such as preparing database statements or opening a connection.
- This does not remove domain-invariant validation in model constructors or validation of external input and configuration.

## 1. Model

Constructor, invariants, state changes as explicit methods.

**Rules:**

- ✅ Domain entities and their invariants live in `model/`, not `repository/`. Reusable pure business rules belong to the owning model or, when genuinely shared by multiple domains, a domain-specific package under `internal/shared/`.
- ✅ Define each domain entity in its own `model/<entity>.go` file. For example, `Account`, `Transaction`, and `Command` belong in `model/account.go`, `model/transaction.go`, and `model/command.go`, respectively. Keep each entity's constructor and methods with its definition.
- ✅ Constructor returns `(*Model, error)` when there are invariants to hold; plain `*Model` otherwise.
- ✅ Invalid state returns a package-level `var Err...`, not a string.
- ✅ State changes are methods named as verbs (`Assign`, `Resolve`).
- ✅ Legitimate values are typed constants with `Valid()`.
- ✅ Fields may be mutated directly, but only inside `core.Model.Touch` so `UpdatedAt` stays correct.
- ✅ Declare every applicable serialization and persistence tag on the domain model itself. For each format that consumes the model, give every exported field an explicit mapping or exclusion (`-`). Use `json` for JSON, `bson` for BSON, `db` for SQL mapping, and the equivalent tag for any other format in use. Match the names and options required by each consumer, including on fields inherited from shared embedded models. Follow each codec's embedding rules to preserve the intended nesting or flattening.
- ✅ Reuse the tagged model wherever the field shape and semantics match. Use a separate DTO, projection, or storage type only when the contract needs a different shape, field types, or exposure rules that the model's tags cannot express. Keep versioned event contracts under the [messaging rules](./messaging.md#event-contracts).

Source: [internal/ticket/model/ticket.go](https://github.com/charmingruby/lab/blob/main/internal/ticket/model/ticket.go)

```go
// internal/ticket/model/ticket.go
type Ticket struct {
	AssigneeID  *string        `db:"assignee_id"  json:"assignee_id"`
	Title       string         `db:"title"        json:"title"`
	Description string         `db:"description"  json:"description"`
	Status      TicketStatus   `db:"status"       json:"status"`
	Priority    TicketPriority `db:"priority"     json:"priority"`
	core.Model  `db:",inline"`
}

type TicketStatus string

const (
	OpenTicketStatus       TicketStatus = "open"
	InProgressTicketStatus TicketStatus = "in_progress"
	ResolvedTicketStatus   TicketStatus = "resolved"
)

func NewTicket(input TicketInput) (*Ticket, error) {
	priority := TicketPriority(input.Priority)
	if !priority.Valid() {
		return nil, ErrInvalidPriority
	}

	return &Ticket{
		Model:       core.NewModel(),
		Title:       input.Title,
		Description: input.Description,
		Status:      OpenTicketStatus,
		Priority:    priority,
	}, nil
}

func (t *Ticket) Assign(assigneeID string) error {
	return t.transitionTo(InProgressTicketStatus, func() {
		t.AssigneeID = &assigneeID
	})
}

func (t *Ticket) Resolve() error {
	return t.transitionTo(ResolvedTicketStatus, nil)
}

func (t *Ticket) transitionTo(status TicketStatus, after func()) error {
	if !t.Status.CanTransitionTo(status) {
		return fmt.Errorf("%w: %s -> %s", ErrInvalidTicketTransition, t.Status, status)
	}

	t.Touch(func(m *core.Model) {
		t.Status = status
		if after != nil {
			after()
		}
	})

	return nil
}
```

---

## 2. Repository (golden source, concrete)

The golden source in `internal/<domain>/repository/`. No interface, no subpackage per provider.

**Rules:**

- ✅ Name the concrete type `<Entity>Repository`, its constructor `New<Entity>Repository`, and its file `<entity>_repository.go`. Use the aggregate name when it is the unit of persistence. A repository with an independent responsibility may use a name that describes that responsibility. Name methods by business meaning.
- ✅ The repository imports exactly one Erebor store toolkit (currently `github.com/charmingruby/erebor/store/postgrex`); the golden source stays concrete.
- ✅ Declare each prepared query name as a Go constant. Reference the same constant as the key in the repository's `map[string]string` and in the execution call. Put the SQL in the map values and prepare the map in the constructor.
- ✅ The constructor takes the store's querier (for SQL, `postgrex.Querier`), so the same repository works over a pool or a transaction.
- ✅ Methods delegate to the store helpers (for SQL, `postgrex.One[T]`, `Many[T]`, `Exec`, `ExecReturning`).
- ✅ All methods take `context.Context` first and return the model or count.
- ✅ Map full records directly to the tagged model when the stored shape matches it. See [model rules](#1-model).
- ✅ Not-found returns `(nil, nil)`.
- ❌ No interface for the golden source — usecases take the concrete repository.
- ❌ No per-method timeout boilerplate — the helpers already bound reads and writes.
- ❌ No repository interface for a second database — a new system of record means a toolkit in Erebor plus a new concrete repository in Lab.

Excerpt from [`ticket_repository.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/repository/ticket_repository.go) showing the insert across declaration, preparation, and execution.

```go
const createTicketQuery = "create ticket"

var ticketQueries = map[string]string{
	createTicketQuery: `
		INSERT INTO tickets
			(id, title, description, status, priority, created_at)
		VALUES
			($1, $2, $3, $4, $5, $6)`,
}

type TicketRepository struct {
	stmts *postgrex.Statements
}

func NewTicketRepository(db postgrex.Querier) (*TicketRepository, error) {
	stmts, err := postgrex.Prepare(db, ticketQueries)
	if err != nil {
		return nil, err
	}

	return &TicketRepository{stmts: stmts}, nil
}

func (r *TicketRepository) Create(ctx context.Context, ticket *model.Ticket) error {
	return postgrex.Exec(ctx, r.stmts, createTicketQuery,
		ticket.ID,
		ticket.Title,
		ticket.Description,
		ticket.Status,
		ticket.Priority,
		ticket.CreatedAt,
	)
}
```

Helper semantics:

| Helper             | Use                                       |
| ------------------ | ----------------------------------------- |
| `One[T]`           | single row → `*T`; no rows → `(nil, nil)` |
| `Many[T]`          | list of rows → `[]T` (never nil)          |
| `Exec`             | write with no return                      |
| `ExecReturning[T]` | write returning a single scalar           |

Reads and writes get a bounded context inside the helper (`DefaultReadTimeout` / `DefaultWriteTimeout`). A missing statement name surfaces as `postgrex.ErrQueryPreparation`.

Repositories are tied to the store they use. There is no `store` port: a second database needs its own Erebor toolkit plus a second concrete repository in Lab, not an adapter swap. `Statements` and the query helpers are SQL-specific; a non-SQL store exposes its own primitives.

Transactions group the concrete repositories in a `Transaction` struct. `Transact` opens the transaction with `postgrex.RunInTx` and rebuilds each repository over the `*sqlx.Tx`:

```go
// internal/<domain>/repository/transaction_manager.go
type Transaction struct {
	<Aggregate>Repository *<Aggregate>Repository
}

func (t *TransactionManager) Transact(ctx context.Context, fn func(Transaction) error) error {
	return postgrex.RunInTx(ctx, t.db, func(tx *sqlx.Tx) error {
		aggregateRepo, err := New<Aggregate>Repository(tx)
		if err != nil {
			return err
		}

		return fn(Transaction{
			<Aggregate>Repository: aggregateRepo,
		})
	})
}
```

---

## 3. usecase

Create `usecase/usecase.go` for the concrete `Usecase` struct and its `New` constructor. Give each business operation its own file beside it, such as `create_ticket.go` or `assign_ticket.go`.

**Rules:**

- ✅ Keep each usecase self-contained: its input and output contracts and operation-specific orchestration live in its own file. When a struct is needed, name it `<Verb><Resource>Input` / `<Verb><Resource>Output`.
- ✅ Prefer a direct scalar parameter or return (`string`, `int`, `bool`, etc.) when only one value is needed. A model can be returned directly or included in an output without copying its fields. An input alias to a model input is valid when both are exactly the same contract (see `CreateTicketInput`). The reference's existing operation-specific one-field structs remain valid; the examples below show the preferred scalar form for new operations.
- ❌ No generic input/output DTOs or shared helper files for usecase flows. Keep operation-specific steps in the operation; put reusable business rules in the owning model or shared domain package, not a workflow helper. This does not replace the established transaction manager, repositories, clients, or error mapping.
- ❌ No repeated payload validation (required/empty fields, structural or format checks) or payload validation tags on inputs. The receiving edge owns these; business validation remains here and in the model. See [validation boundaries](./architecture.md#validation-boundaries).
- ✅ Infra failures wrap as internal errors with `customerr.Internal(message, err)`.
- ✅ Domain outcomes map: missing → `NotFound`, duplicate → `Conflict`, invalid → `Validation`.
- ✅ Atomic writes (multi-repo or read-modify-write) go through the transaction manager. See [architecture.md](./architecture.md#transaction-safety).
- ✅ One `*Usecase` built with `New(...)`, shared by endpoints and public readers.
- ✅ Best-effort side effects (e.g. notifier) stay outside the transaction and never fail the usecase — log and continue. Best-effort describes failure handling, not asynchronous execution. If you write a test for the failure path, use the `memory.go` fake, see [testing.md](./testing.md).
- ❌ No interface on the usecase — a single implementation needs no port.
- ✅ Endpoints/listeners map inbound DTOs to usecase inputs. Usecases may construct outbound events using contract types from the module's root `event/` or `internal/shared/event/`, never from a delivery or usecase package. Contract ownership: [messaging.md](./messaging.md#event-contracts).
- ❌ No raw storage handle — the concrete repository only.

### [Usecase constructor](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/usecase.go)

```go
type Usecase struct {
	ticketRepo *repository.TicketRepository
	txManager  *repository.TransactionManager
	notifier   client.Notifier
}

func New(
	ticketRepo *repository.TicketRepository,
	txManager *repository.TransactionManager,
	notifier client.Notifier,
) *Usecase {
	return &Usecase{
		ticketRepo: ticketRepo,
		txManager:  txManager,
		notifier:   notifier,
	}
}
```

### Operation examples

Simple case — adapted from `create_ticket.go` to illustrate a scalar return for a single ID:

```go
type CreateTicketInput = model.TicketInput

func (u *Usecase) CreateTicket(
	ctx context.Context,
	input CreateTicketInput,
) (string, error) {
	ticket, err := model.NewTicket(input)
	if err != nil {
		return "", customerr.Validation(err.Error())
	}

	if err := u.ticketRepo.Create(ctx, ticket); err != nil {
		return "", customerr.Internal("failed to create ticket", err)
	}

	return ticket.ID, nil
}
```

Read case — [`get_ticket.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/get_ticket.go) — adapted to illustrate a single scalar input and direct model return:

```go
func (u *Usecase) GetTicket(ctx context.Context, ticketID string) (*model.Ticket, error) {
	ticket, err := u.ticketRepo.FindByID(ctx, ticketID)
	if err != nil {
		return nil, customerr.Internal("failed to find ticket by id", err)
	}

	if ticket == nil {
		return nil, customerr.NotFound("ticket not found")
	}

	return ticket, nil
}
```

Transactional case — [`assign_ticket.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/assign_ticket.go) (shape only; the real file also sends a best-effort notification after commit, which never fails the usecase):

```go
func (u *Usecase) AssignTicket(
	ctx context.Context,
	input AssignTicketInput,
) error {
	err := u.txManager.Transact(ctx, func(tx repository.Transaction) error {
		ticket, err := tx.TicketRepo.FindByID(ctx, input.TicketID)
		if err != nil {
			return customerr.Internal("failed to find ticket", err)
		}

		if ticket == nil {
			return customerr.NotFound("ticket not found")
		}

		if err := ticket.Assign(input.AssigneeID); err != nil {
			return customerr.Validation(err.Error())
		}

		if err := tx.TicketRepo.Update(ctx, ticket); err != nil {
			return customerr.Internal("failed to update ticket", err)
		}

		return nil
	})

	return err
}
```

---

## 4. http/endpoint

One delivery mechanism. Parse the request, call the use case, write the response. Route registration lives here too, in `New` — paths, verbs, and per-route middlewares stay next to the handlers they mount.

**Rules:**

- ✅ Each endpoint owns its request and response DTOs (when applicable), declared beside its handler in its own file. Name them for the operation/resource and version, such as `<Action>V<N>Request` and `<Action>V<N>Response`; the reference read endpoint also uses `TicketV1Response` in `get_ticket_v1.go`. Add validation tags to body request DTOs. Empty responses and requests without bodies do not need artificial DTOs.
- ✅ Keep parsing, validation, input mapping, the usecase call, and response mapping in the handler.
- ❌ No shared endpoint DTOs, anonymous request/response structs, or shared helper files for endpoint-specific flows. Use existing reusable Erebor transport helpers and the established error mapping; keep route registration in `endpoint.go`.
- ✅ Validate payload presence, required/non-empty fields, and structure/format only at this edge, through Erebor helpers, before mapping to usecase input. Do not move business rules into DTO validation. See [validation boundaries](./architecture.md#validation-boundaries).
- ✅ Setters answer "created", reads answer "ok".
- ✅ Every application error goes to `customerr.HandleHTTPErr` (typed errors map to statuses per [architecture.md](./architecture.md#error-flow); missing path params use `httpx.WriteBadRequest`).
- ✅ Path params via Erebor's `httpx.GetPathParam`.
- ✅ Group routes per aggregate under their API version in `New(r chi.Router, uc *usecase.Usecase)` (e.g. `/v1/...`); see [versioning.md](./versioning.md).
- ❌ No business logic or repository access in the endpoint. ❌ Don't hand-roll decode/validate.

Source: [internal/ticket/http/endpoint/endpoint.go](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/endpoint.go), [internal/ticket/http/endpoint/create_ticket_v1.go](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/create_ticket_v1.go)

```go
// internal/ticket/http/endpoint/endpoint.go
func New(r chi.Router, uc *usecase.Usecase) *Endpoint {
	ep := &Endpoint{uc: uc}

	r.Route("/v1/tickets", func(r chi.Router) {
		r.Post("/", ep.CreateTicketV1)
		r.Get("/{id}", ep.GetTicketV1)
		r.Patch("/{id}/assign", ep.AssignTicketV1)
	})

	return ep
}
```

```go
// Adapted from internal/ticket/http/endpoint/create_ticket_v1.go for the scalar-return usecase above.
type CreateTicketV1Request struct {
	Title       string `json:"title"       validate:"required,min=1"`
	Description string `json:"description" validate:"required,min=1"`
	Priority    string `json:"priority"    validate:"required,min=1"`
}

type CreateTicketV1Response struct {
	ID string `json:"id"`
}

func (e *Endpoint) CreateTicketV1(w http.ResponseWriter, r *http.Request) {
	ctx := r.Context()

	request, err := httpx.ParseRequest[CreateTicketV1Request](w, r)
	if err != nil {
		return
	}

	ticketID, err := e.uc.CreateTicket(ctx, usecase.CreateTicketInput{
		Title:       request.Title,
		Description: request.Description,
		Priority:    request.Priority,
	})
	if err != nil {
		customerr.HandleHTTPErr(w, r, err)
		return
	}

	httpx.WriteCreatedResponse(w, CreateTicketV1Response{
		ID: ticketID,
	})
}
```

---

## 5. Wiring entry points

`main` starts and stops the process and owns shared resources such as the database and transport servers. Each domain's `<domain>.go` constructs its repositories, transaction manager, adapters, and usecase. It passes that usecase to the domain's inbound handlers or public readers.

| Entry point | Where to configure it |
| --- | --- |
| HTTP | `main` creates the server and passes its router to the domain. `http/endpoint/endpoint.go` groups routes by version and binds verbs, handlers, and route middleware. |
| gRPC | `main` owns the gRPC server. The domain wires a handler backed by its usecase and registers the service before the server starts. Keep request mapping in the gRPC handler package. |
| Queue consumer | The domain returns its listeners. `main` connects each topic to the matching `Handle` and starts consumption under the process context. See the [listener registration](./messaging.md#wiring-in-main). |
| Cross-domain read | The producer's composition root constructs its public reader. The consumer takes it through its own port. See [cross-domain reads](./cross-module-reads.md). |

**Rules:**

- ✅ One composition root per module, with constructors for its transports and public readers as needed.
- ✅ Concrete repository + client adapters wired here.
- ❌ No wiring in usecases — declarative, top-down.

### HTTP startup and registration

In [`cmd/api/main.go`](https://github.com/charmingruby/lab/blob/main/cmd/api/main.go), the process loads configuration, connects to PostgreSQL, creates the HTTP server, and mounts the domain before starting the server. This excerpt shows the registration step.

```go
srv, router := httpx.NewServer(cfg.Port)

if err := ticket.New(router, db); err != nil {
	log.Error("ticket: module error", "error", err)
	return err
}
```

[`ticket.New`](https://github.com/charmingruby/lab/blob/main/internal/ticket/ticket.go) wires the domain and hands the usecase to [`endpoint.New`](#4-httpendpoint), which registers the routes.

```go
// internal/ticket/ticket.go
func New(r chi.Router, db *sqlx.DB) error {
	txManager := repository.NewTransactionManager(db)

	ticketRepo, err := repository.NewTicketRepository(db)
	if err != nil {
		return err
	}

	endpoint.New(r, usecase.New(ticketRepo, txManager, notifier.NewConsole()))

	return nil
}
```

---

## 6. Tests for a feature

Use the [project policy](./project-policy.md#testing) to select the layers and the [testing guide](./testing.md#required-coverage-and-placement) to place the tests.

| Reference | What it covers |
| --- | --- |
| [`usecase/create_ticket_test.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/create_ticket_test.go) | Rejects an unsupported priority and verifies the initial state of a persisted ticket. |
| [`http/endpoint/create_ticket_v1_test.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/create_ticket_v1_test.go) | Checks malformed JSON, maps a domain validation error to HTTP 422, and verifies that the HTTP 201 response identifies a stored ticket. |

For wider structural changes, see [architecture](./architecture.md), [versioning](./versioning.md), and [cross-module reads](./cross-module-reads.md).
