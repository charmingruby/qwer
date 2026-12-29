# Testing

Use the [project policy](./project-policy.md#testing) to decide which layers receive new or updated tests.

## Required coverage and placement

| Flag | Behavior to verify | Placement |
| --- | --- | --- |
| `usecase` | Business outcomes, relevant failure paths, state changes, and observable effects of transactions. | `usecase/<action>_test.go` |
| `delivery` | Input parsing and validation, response and error mapping, and observable effects specific to the transport. | `http/endpoint/<action>_v<n>_test.go`, or beside the gRPC handler or listener |
| `repository` | Mapping, queries, or database guarantees whose behavior is exercised directly through the repository. | `repository/<aggregate>_repository_test.go` |

A usecase or delivery test can use PostgreSQL and assert persisted state even when `repository` is `false`. Choose the layer that exposes the behavior directly. For example, a test with PostgreSQL can prove that concurrent saves with the same revision yield one success and one conflict. A delivery test can prove that a conflict maps to HTTP 409 without reproducing the concurrent execution.

A publishing endpoint must prove publication when that is part of its contract. Listener tests cover the event mapping and relevant failure, skip, or idempotency behavior. Broker-specific decoding and ack/redelivery belong at the adapter boundary.

When a module uses multiple inbound mechanisms, put the transport paths under `delivery/`. Keep test setup beside the tests that use it. Keep tests in the responsible package. Avoid tests at the module root and direct tests of composition files. Put model-only tests beside the model and keep them free of infrastructure. The manifest flags govern usecase, delivery, and repository tests.

## Test conventions

- Use real implementations. External integrations use a local or sandboxed provider or a stateful in-memory fake as described in [external integrations](./external-integrations.md#testing-an-integration).
- Use table-driven cases with one behavior per row and a fresh stack per case. Tests that exercise persistence use a real, isolated golden source. Prepare any prior state through the real stack.
- Assert an observable outcome, such as a result, typed error, persisted effect, or publication. Exercise transaction behavior through the effect the transaction protects.
- Synchronize concurrent tests on observable events. A test that depends on `time.Sleep` to pass hides a race.

## Verification

- Run the relevant existing and changed tests. For a focused check, use `go test ./internal/<domain>/... -run TestName -race` with a real golden source where required.
- Run `task lint` and inspect any formatting changes. Follow any additional verification commands in the repository instructions.

## Executable HTTP scenarios

Maintain self-contained Hurl documentation for every exposed HTTP operation under `api/<module>/`. Follow [Executable API documentation](api.md) for layout, setup, assertions, and verification. These scenarios complement the required tests above.
