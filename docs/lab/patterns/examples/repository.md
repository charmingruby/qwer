# Repository examples

The ticket repository prepares named SQL once and reads into the tagged `model.Ticket`. [Lab ticket repository](https://github.com/charmingruby/lab/blob/main/internal/ticket/repository/ticket_repository.go)

```go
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
