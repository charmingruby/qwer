# Executable API documentation

Hurl is the standard for documenting and exercising HTTP APIs in Lab services. Keep the complete collection in the service repository, beside the implementation, so a checkout contains every call needed to use its exposed API.

## Layout and ownership

Use `api/<module>/<scenario>.hurl` at the repository root. The module directory follows the owning service module (`api/ticket/` for `internal/ticket/`). In repositories with multiple service binaries, use `api/<service>/<module>/<scenario>.hurl` to disambiguate ownership. Name scenarios by behavior, including a version suffix when contracts coexist, such as `create-v1.hurl` and `assign-not-found-v1.hurl`.

Cover every exposed HTTP operation with a successful example and relevant validation, not-found, conflict, and other caller-visible failure cases. Keep headers, payloads, expected status codes, and contract assertions in the files. When a contract changes, update its Hurl scenarios in the same change. Link the collection and execution instructions from the service README.

## Self-contained scenarios

Every file must run on its own after the documented service setup. Define local defaults inside the file with `[Options]` and `variable:`; use the variable in request URLs. Use `base_url` for a direct service or a descriptive gateway variable such as `kong_url` when appropriate:

```hurl
POST {{base_url}}/v1/tickets/
Content-Type: application/json
[Options]
variable: base_url=http://localhost:4000
{
  "title": "Example ticket",
  "description": "Created by Hurl",
  "priority": "high"
}
HTTP 201
[Captures]
ticket_id: jsonpath "$.id"
[Asserts]
jsonpath "$.id" isString

GET {{base_url}}/v1/tickets/{{ticket_id}}
HTTP 200
[Asserts]
jsonpath "$.status" == "open"
```

Create prerequisites through HTTP calls in the same file and capture generated identifiers. Never depend on another file having run, execution order, copied response IDs, a private client collection, or a required external variables file. If the API cannot provision a prerequisite, document reproducible local fixtures and their setup in the repository. Avoid shared mutable fixture state so scenarios can be repeated independently. Document any persisted test data and reset procedure. Never commit credentials; document secure injection when authentication is required.

## Execution and verification

Install Hurl and its `hurlfmt` companion. From the repository root:

```sh
hurl --test api/ticket/create-v1.hurl
hurl --test api/*/*.hurl
hurlfmt --check api/*/*.hurl
```

For a multi-service layout, use `api/*/*/*.hurl` instead. Document the actual local URL, infrastructure, migrations, service startup, and fixture requirements in the repository. A Taskfile shortcut may wrap these commands, but each file must remain directly executable with Hurl.

Validate syntax with `hurlfmt --check`, then execute against the real running service. Report unavailable infrastructure separately from successful checks. Hurl is executable caller documentation and smoke coverage; it complements the required usecase and delivery tests described in [Testing](testing.md).

Reference collection: [Lab API scenarios](https://github.com/charmingruby/lab/tree/main/api).
