## 1. Model

Constructor, invariants, state changes as explicit methods.

**Rules:**

- ✅ Domain entities and their invariants live in `model/`, not `repository/`. Reusable pure business rules belong to the owning model or, when genuinely shared by multiple domains, a domain-specific package under `internal/shared/`.
- ✅ Give each entity its own file with its constructor and methods. For example, keep `Ticket`, `NewTicket`, and `Assign` in `model/ticket.go`.
- ✅ Constructor returns `(*Model, error)` when there are invariants to hold; plain `*Model` otherwise.
- ✅ Invalid state returns a package-level `var Err...`, not a string.
- ✅ State changes are methods named as verbs (`Assign`, `Resolve`).
- ✅ Legitimate values are typed constants with `Valid()`.
- ✅ Fields may be mutated directly, but only inside `core.Model.Touch` so `UpdatedAt` stays correct.
- ✅ On the model, give every exported field a tag or explicit exclusion (`-`) for each format that uses it, such as `json`, `bson`, or `db`. Include fields from embedded models and follow each codec's rules for names, options, and nesting.
- ✅ Reuse the tagged model wherever the field shape and semantics match. Use a separate DTO, projection, or storage type only when the contract needs a different shape, field types, or exposure rules that the model's tags cannot express. Keep versioned event contracts under the [messaging rules](../messaging.md#event-contracts).

## Examples

Read the [complete examples](examples/model.md) when introducing an unfamiliar structure, when local code does not resolve the implementation shape, or when uncertain.
