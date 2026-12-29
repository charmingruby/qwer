# Endpoint examples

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
