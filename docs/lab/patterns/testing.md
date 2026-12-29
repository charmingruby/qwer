## 6. Tests for a feature

Use the [project policy](../project-policy.md#testing) to select the layers and the [testing guide](../testing.md#required-coverage-and-placement) to place the tests.

| Reference | What it covers |
| --- | --- |
| [`usecase/create_ticket_test.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/usecase/create_ticket_test.go) | Rejects an unsupported priority and verifies the initial state of a persisted ticket. |
| [`http/endpoint/create_ticket_v1_test.go`](https://github.com/charmingruby/lab/blob/main/internal/ticket/http/endpoint/create_ticket_v1_test.go) | Checks malformed JSON, maps a domain validation error to HTTP 422, and verifies that the HTTP 201 response identifies a stored ticket. |

For wider structural changes, see [architecture](../architecture.md), [versioning](../versioning.md), and [cross-module reads](../cross-module-reads.md).
