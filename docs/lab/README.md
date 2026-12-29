# Lab guides

These guides describe the architecture and engineering conventions for services that follow the Lab standard. The [Lab repository](https://github.com/charmingruby/lab) provides the reference implementation and is the architectural source of truth: if these guides diverge from the reference ticket module, correct the guides rather than changing Lab to fit the documentation.

- [Project policy](./project-policy.md) — how the Lab workflow interprets `lab.yml`
- [Architecture overview](./architecture.md) — runtime flow, request lifecycle, domain structure
- [Infrastructure: Erebor](./platform.md) — library consumption, ownership boundaries, and application config
- [Glossary](./glossary.md) — domain terms with source file links
- [Coding patterns](./coding-patterns.md) — folder layouts, code examples, and test placement
- [Cross-module reads](./cross-module-reads.md) — the client-port pattern for inter-domain data
- [External integrations](./external-integrations.md) — storage, email, cache, third-party APIs
- [Messaging](./messaging.md) — event contracts, publishers, listeners, wiring in main
- [Versioning](./versioning.md) — endpoint-level versioning with v1-to-v2 example
- [Testing](./testing.md) — test conventions and verification steps
- [Engineering principles](./principles.md) — design defaults and architecture rules

- [Executable API documentation](./api.md) — self-contained Hurl scenarios by service module
