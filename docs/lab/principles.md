# Engineering principles

- Start with the [reference ticket module](https://github.com/charmingruby/lab/tree/main/internal/ticket). Where it offers no precedent, choose the smallest design that makes the behavior clear.
- Give each layer one responsibility. Keep transport mapping in the delivery layer, business orchestration in the usecase, and integration details at the adapter boundary. See the [dependency spine](./architecture.md#domain-structure).
- Prefer inferred types where they remain clear. Use specific types and write comments that explain intent or usage.
- Raise conflicts between the requested change and architectural rules. Get approval before departing from a required boundary.

See [Architecture](./architecture.md) for boundaries and validation, [Infrastructure: Erebor](./platform.md) for ownership, and [Testing](./testing.md) for verification.
