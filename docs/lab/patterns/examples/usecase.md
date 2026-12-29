# Usecase examples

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
