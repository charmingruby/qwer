# Versioning

Version caller-facing boundaries for any `<domain>`; the endpoint layout below applies to HTTP.

- **For HTTP, version the endpoint, not the folder.** A breaking change adds a new endpoint beside the old one. The rest stays on the old version.
- **The registrar never carries a version suffix.** It's the single place mapping every endpoint version to its route. Deprecate the old version by removing its registration once callers migrate — don't mutate its behavior in place.
- **Every protocol versions at the caller-facing boundary**: HTTP registers a new route, gRPC a new service, messaging a new event/queue version for producers and consumers alike.
- **Never version `model/`, `usecase/`, or `repository/`.** These stay single-version regardless of how many API versions call them.

Messaging versions event and listener packages as described in [messaging.md](./messaging.md#event-contracts); the HTTP folder rule does not apply to those packages.

Source: [internal/ticket/http/endpoint/](https://github.com/charmingruby/lab/tree/main/internal/ticket/http/endpoint/), [internal/ticket/http/endpoint/endpoint.go](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/endpoint.go)

## Example — v1 → v2

Suppose v2 renames the JSON field `title` to `name`. Define the new request in `create_ticket_v2.go` and map it to the existing usecase input.

```go
type CreateTicketV2Request struct {
	Name        string `json:"name"        validate:"required,min=1"`
	Description string `json:"description" validate:"required,min=1"`
	Priority    string `json:"priority"    validate:"required,min=1"`
}
```

After parsing the v2 request, pass the renamed field as `Title`.

```go
output, err := e.uc.CreateTicket(ctx, usecase.CreateTicketInput{
	Title:       request.Name,
	Description: request.Description,
	Priority:    request.Priority,
})
```

In `endpoint.go`, add v2 alongside the existing v1 route group. Keep the v1 group until its callers migrate.

```go
r.Route("/v2/tickets", func(r chi.Router) {
	r.Post("/", ep.CreateTicketV2)
})
```
