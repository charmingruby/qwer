# Lab examples

## HTTP-only domain

The [Ticket module](https://github.com/charmingruby/lab/tree/main/internal/ticket) has one inbound mechanism. This tree shows the files used in the examples.

```text
internal/ticket/
├── ticket.go
├── http/
│   └── endpoint/
│       ├── endpoint.go
│       ├── create_ticket_v1.go
│       └── create_ticket_v1_test.go
├── model/
│   └── ticket.go
├── repository/
│   ├── ticket_repository.go
│   └── transaction_manager.go
└── usecase/
    ├── create_ticket.go
    ├── create_ticket_test.go
    ├── get_ticket.go
    └── assign_ticket.go
```

## Create a ticket

1. [`ticket.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/ticket.go) assembles the repository, usecase, and endpoint. [`endpoint.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/endpoint.go) registers the routes.
2. [`create_ticket_v1.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/create_ticket_v1.go) owns the request and response DTOs, parses the body, calls `CreateTicket`, and returns HTTP 201.
3. [`create_ticket.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/create_ticket.go) asks [`model.NewTicket`](https://github.com/charmingruby/lab/blob/main/internal/ticket/model/ticket.go) to enforce domain invariants and calls `TicketRepository.Create`.
4. [`ticket_repository.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/repository/ticket_repository.go) prepares the SQL in the constructor. The Go constant identifies the same query in the map and in the execution call.

Excerpt from the repository showing the insert and execution:

```go
const createTicketQuery = "create ticket"

var ticketQueries = map[string]string{
	createTicketQuery: `
		INSERT INTO tickets
			(id, title, description, status, priority, created_at)
		VALUES
			($1, $2, $3, $4, $5, $6)`,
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

## Read or update a ticket

| Scenario | Reference | What to follow |
| --- | --- | --- |
| Read by ID | [`get_ticket.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/get_ticket.go) | The repository returns a model or nil. The usecase maps a missing ticket to a typed not-found error. |
| Assign a ticket | [`assign_ticket.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/assign_ticket.go) | The usecase owns the read-modify-write transaction. It calls the model to change the state, persists it through the transaction repository, and sends the best-effort notification after commit. |

## Test the behavior at its boundary

Read the [project policy](./project-policy.md#testing) before choosing which tests to write.

| Case | Where to test it |
| --- | --- |
| Invalid priority is rejected and a valid ticket is stored with its initial state. | [`usecase/create_ticket_test.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/create_ticket_test.go) exercises the business outcome with PostgreSQL. |
| Malformed JSON returns 400, a validation error maps to 422, and a successful request returns 201 with the ticket ID. | [`http/endpoint/create_ticket_v1_test.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/create_ticket_v1_test.go) exercises the HTTP contract and verifies that the returned ID refers to a stored ticket. |

A separate repository test makes sense when the flag is enabled and a database behavior still needs direct coverage. See [test coverage and placement](./testing.md#required-coverage-and-placement).

## Domain with two inbound mechanisms

For a domain that already serves HTTP and starts consuming an event, this example shows the [delivery layout](./architecture.md#delivery-mechanism-layout) after adding the listener.

```text
internal/order/
├── order.go
├── delivery/
│   ├── http/endpoint/
│   └── listener/on_payment_confirmed_v1/
├── event/
├── repository/
└── usecase/
```

The handler and listener each pass input to a usecase. Event contracts stay in `event/`. If the domain only adds outbound publishing, its HTTP files stay under `http/`. See [messaging](./messaging.md) for the listener and publisher examples.
