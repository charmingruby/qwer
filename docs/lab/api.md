# Executable API documentation

Hurl is the standard for documenting HTTP API calls in Lab services. Keep every exposed operation in the service repository so a checkout contains the request collection.

## Layout and ownership

Use `api/<module>/<operation>-v<n>.hurl` at the repository root, following the owning module: `api/ticket/` documents `internal/ticket/`. When multiple services require disambiguation, use `api/<service>/<module>/`.

Each file contains exactly one API request: method, URL, headers, and body where applicable. Name files after operations, such as `create-v1.hurl`, `get-v1.hurl`, and `assign-v1.hurl`. Do not create files for test scenarios, error cases, setup requests, or chained workflows. Behavior coverage belongs in the service tests.

## Variables and prerequisites

Define the local URL and request inputs inside each file with `[Options]` and `variable:`. Use `base_url` for a direct service or a descriptive variable such as `kong_url` for a gateway:

```hurl
GET {{base_url}}/v1/tickets/{{ticket_id}}
[Options]
variable: base_url=http://localhost:4000
variable: ticket_id=replace-with-ticket-id
```

A read or update file contains only that request. Document required existing resources in the README. The caller obtains their IDs and fills in the file's variables before execution; creating a resource is a separate API call. No external variables file or private client collection is required. Never commit credentials; document secure injection when authentication is required.

## Execution and verification

Document infrastructure, migrations, service startup, the local URL, and any required resource IDs in the service README. Install Hurl and its `hurlfmt` companion, then execute a selected call:

```sh
hurl api/ticket/get-v1.hurl
hurlfmt --check api/*/*.hurl
```

For a multi-service layout, adjust the formatting glob to `api/*/*/*.hurl`. Taskfile shortcuts may wrap these commands. Do not run the collection as an ordered test suite or require response captures and assertions for API documentation.

Update the relevant request files alongside HTTP contract changes. Validate syntax with `hurlfmt --check` and exercise the affected call against the real service when available; report missing infrastructure separately from successful checks. Required behavior tests remain governed by [Testing](implementation.md#required-coverage-and-placement).

Reference collection: [Lab API calls](https://github.com/charmingruby/lab/tree/main/api).
