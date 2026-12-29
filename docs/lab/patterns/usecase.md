## 3. usecase

Create `usecase/usecase.go` for the concrete `Usecase` struct and its `New` constructor. Give each business operation its own file beside it, such as `create_ticket.go` or `assign_ticket.go`.

**Rules:**

- ✅ Keep each usecase self-contained: its input and output contracts and operation-specific orchestration live in its own file. When a struct is needed, name it `<Verb><Resource>Input` / `<Verb><Resource>Output`.
- ✅ Prefer a direct scalar parameter or return (`string`, `int`, `bool`, etc.) when only one value is needed. A model can be returned directly or included in an output without copying its fields. An input alias to a model input is valid when both are exactly the same contract (see `CreateTicketInput`). The reference's existing operation-specific one-field structs remain valid; the examples below show the preferred scalar form for new operations.
- ❌ No generic input/output DTOs or shared helper files for usecase flows. Keep operation-specific steps in the operation; put reusable business rules in the owning model or shared domain package, not a workflow helper. This does not replace the established transaction manager, repositories, clients, or error mapping.
- ❌ No repeated payload validation (required/empty fields, structural or format checks) or payload validation tags on inputs. The receiving edge owns these; business validation remains here and in the model. See [validation boundaries](../architecture.md#validation-boundaries).
- ✅ Infra failures wrap as internal errors with `customerr.Internal(message, err)`.
- ✅ Domain outcomes map: missing → `NotFound`, duplicate → `Conflict`, invalid → `Validation`.
- ✅ Atomic writes (multi-repo or read-modify-write) go through the transaction manager. See [architecture.md](../architecture.md#transaction-safety).
- ✅ One `*Usecase` built with `New(...)`, shared by endpoints and public readers.
- ✅ Best-effort side effects (e.g. notifier) stay outside the transaction and never fail the usecase — log and continue. Best-effort describes failure handling, not asynchronous execution. If you write a test for the failure path, use the `memory.go` fake, see [testing.md](../testing.md).
- ❌ No interface on the usecase — a single implementation needs no port.
- ✅ Endpoints/listeners map inbound DTOs to usecase inputs. Usecases may construct outbound events using contract types from the module's root `event/` or `internal/shared/event/`, never from a delivery or usecase package. Contract ownership: [messaging.md](../messaging.md#event-contracts).
- ❌ No raw storage handle — the concrete repository only.

## Examples

Read the [complete examples](examples/usecase.md) when introducing an unfamiliar structure, when local code does not resolve the implementation shape, or when uncertain.
