# Lab implementation examples

These excerpts illustrate [Implementation](implementation.md). The ticket fields, methods, and dependencies belong to the reference domain. Use the excerpt for the behavior you are adding or changing.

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

The event contract stays in `event/`. Outbound publishing alone leaves the HTTP layout flat. See [delivery layout](architecture.md#delivery-mechanism-layout) and [messaging](messaging.md).

## Model

This excerpt shows the entity, its format tags, and a constructor that checks an invariant. A read-only repository method only needs the model shape and tags for the data it reads. Use the [full Ticket model](https://github.com/charmingruby/lab/blob/main/internal/ticket/model/ticket.go) for Ticket-specific state changes such as `Assign` and `Resolve`. Add mutation methods only for state changes the domain requires.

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
```

## Repository

### Prepared query and read

For each PostgreSQL query, declare a name constant, use it as the key in the repository's `map[string]string`, and reuse it when executing the prepared statement. Put the SQL in the map value. Prepare the map once per repository instance in the constructor.

This read maps a row to the tagged model and passes a missing row through as `(nil, nil)`. No constructor or state change runs on the returned model. [Lab ticket repository](https://github.com/charmingruby/lab/blob/main/internal/ticket/repository/ticket_repository.go)

```go
// Use the same key in the SQL map and the execution call.
const findTicketByIDQuery = "find ticket by id"

var ticketQueries = map[string]string{
	findTicketByIDQuery: `
		SELECT * FROM tickets
		WHERE id = $1 AND deleted_at IS NULL`,
}

type TicketRepository struct {
	stmts *postgrex.Statements
}

func NewTicketRepository(db postgrex.Querier) (*TicketRepository, error) {
	// Prepare the repository's SQL once per instance.
	stmts, err := postgrex.Prepare(db, ticketQueries)
	if err != nil {
		return nil, err
	}

	return &TicketRepository{stmts: stmts}, nil
}

func (r *TicketRepository) FindByID(ctx context.Context, id string) (*model.Ticket, error) {
	return postgrex.One[model.Ticket](ctx, r.stmts, findTicketByIDQuery, id)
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

### Repository transaction manager

Use this setup for an operation that must run atomically. Rebuild each participating repository over the transaction handle so all operations use the same transaction.

```go
// internal/ticket/repository/transaction_manager.go
type Transaction struct {
	TicketRepo *TicketRepository
}

func (t *TransactionManager) Transact(ctx context.Context, fn func(Transaction) error) error {
	return postgrex.RunInTx(ctx, t.db, func(tx *sqlx.Tx) error {
		ticketRepo, err := NewTicketRepository(tx)
		if err != nil {
			return err
		}

		return fn(Transaction{
			TicketRepo: ticketRepo,
		})
	})
}
```

## Usecase

### [Usecase constructor](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/usecase.go)

Inject only the dependencies the domain operations use. In Ticket, the repository handles persistence, the transaction manager supports assignment, and the notifier supports notifications. A usecase that only reads can take the repository alone.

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

### Transactional usecase

This excerpt shows load, domain change, and save inside a single transaction. `Assign` is specific to Ticket. The [full assignment usecase](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/assign_ticket.go) also sends a best-effort notification after commit.

```go
func (u *Usecase) AssignTicket(
	ctx context.Context,
	input AssignTicketInput,
) error {
	return u.txManager.Transact(ctx, func(tx repository.Transaction) error {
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
}
```

## Endpoint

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

## Wiring

#### HTTP startup and registration

In [`cmd/api/main.go`](https://github.com/charmingruby/lab/blob/main/cmd/api/main.go), the process loads configuration, connects to PostgreSQL, creates the HTTP server, and mounts the domain before starting the server. This excerpt shows the registration step.

```go
srv, router := httpx.NewServer(cfg.Port)

if err := ticket.New(router, db); err != nil {
	log.Error("ticket: module error", "error", err)
	return err
}
```

[`ticket.New`](https://github.com/charmingruby/lab/blob/main/internal/ticket/ticket.go) wires the domain and hands the usecase to [`endpoint.New`](implementation.md#endpoint), which registers the routes.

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

## 6. Tests for a feature

Use [Testing](implementation.md#testing) to select coverage and place tests.

| Reference | What it covers |
| --- | --- |
| [`usecase/create_ticket_test.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/create_ticket_test.go) | Rejects an unsupported priority and verifies the initial state of a persisted ticket. |
| [`http/endpoint/create_ticket_v1_test.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/create_ticket_v1_test.go) | Checks malformed JSON, maps a domain validation error to HTTP 422, and verifies that the HTTP 201 response identifies a stored ticket. |

For wider structural changes, see [architecture](architecture.md), [versioning](versioning.md), and [cross-module reads](cross-module-reads.md).
