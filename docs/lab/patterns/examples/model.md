# Model examples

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
