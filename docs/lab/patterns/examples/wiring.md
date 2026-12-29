# Wiring examples

### HTTP startup and registration

In [`cmd/api/main.go`](https://github.com/charmingruby/lab/blob/main/cmd/api/main.go), the process loads configuration, connects to PostgreSQL, creates the HTTP server, and mounts the domain before starting the server. This excerpt shows the registration step.

```go
srv, router := httpx.NewServer(cfg.Port)

if err := ticket.New(router, db); err != nil {
	log.Error("ticket: module error", "error", err)
	return err
}
```

[`ticket.New`](https://github.com/charmingruby/lab/blob/main/internal/ticket/ticket.go) wires the domain and hands the usecase to [`endpoint.New`](../endpoint.md#4-httpendpoint), which registers the routes.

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
