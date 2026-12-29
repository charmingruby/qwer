# Common coding rules

## Readability

- Separate logical steps with a blank line: setup, validation, domain work, persistence/publishing, and response/return. This applies to constructors, handlers, usecases, adapters, and tests.
- Keep an operation and its immediate error check together (`value, err := ...` followed by `if err != nil`). After that error-handling block, add a blank line before the next logical step or final return.
- Keep tightly related assignments together; do not put a blank line after every statement. Prefer whitespace over comments that merely label each step.

See the constructor in the [repository example](examples/repository.md).
## Constructors

- Trust injected dependencies. Do not add `nil` guards for usecases, repositories, publishers, clients, or other dependencies; the composition root owns correct wiring.
- A constructor that only assigns dependencies returns `*Type`, not `(*Type, error)`. Return an error only for genuinely fallible initialization, such as preparing database statements or opening a connection.
- This does not remove domain-invariant validation in model constructors or validation of external input and configuration.
