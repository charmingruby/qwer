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

The event contract stays in `event/`. Outbound publishing alone leaves the HTTP layout flat. See [delivery layout](../architecture.md#delivery-mechanism-layout) and [messaging](../messaging.md).

