## 4. http/endpoint

One delivery mechanism. Parse the request, call the use case, write the response. Route registration lives here too, in `New` — paths, verbs, and per-route middlewares stay next to the handlers they mount.

**Rules:**

- ✅ Each endpoint owns its request and response DTOs (when applicable), declared beside its handler in its own file. Name them for the operation/resource and version, such as `<Action>V<N>Request` and `<Action>V<N>Response`; the reference read endpoint also uses `TicketV1Response` in `get_ticket_v1.go`. Add validation tags to body request DTOs. Empty responses and requests without bodies do not need artificial DTOs.
- ✅ Keep parsing, validation, input mapping, the usecase call, and response mapping in the handler.
- ❌ No shared endpoint DTOs, anonymous request/response structs, or shared helper files for endpoint-specific flows. Use existing reusable Erebor transport helpers and the established error mapping; keep route registration in `endpoint.go`.
- ✅ Validate payload presence, required/non-empty fields, and structure/format only at this edge, through Erebor helpers, before mapping to usecase input. Do not move business rules into DTO validation. See [validation boundaries](../architecture.md#validation-boundaries).
- ✅ Setters answer "created", reads answer "ok".
- ✅ Every application error goes to `customerr.HandleHTTPErr` (typed errors map to statuses per [architecture.md](../architecture.md#error-flow); missing path params use `httpx.WriteBadRequest`).
- ✅ Path params via Erebor's `httpx.GetPathParam`.
- ✅ Group routes per aggregate under their API version in `New(r chi.Router, uc *usecase.Usecase)` (e.g. `/v1/...`); see [versioning.md](../versioning.md).
- ❌ No business logic or repository access in the endpoint. ❌ Don't hand-roll decode/validate.

## Examples

Read the [complete examples](examples/endpoint.md) when introducing an unfamiliar structure, when local code does not resolve the implementation shape, or when uncertain.
