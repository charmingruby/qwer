# Lab guides

The [Lab reference](https://github.com/charmingruby/lab) remains the architectural source of truth; correct guides that diverge from its reference module. A derived service need not retain that module.

For agent work, `lab-docs` owns reading selection. Every implementation reads [Implementation](implementation.md) in full. [Examples](examples.md) are grouped by subject; specialized guides load through explicit, cumulative triggers in the skill. Existing principles, policy, testing, and coding-pattern links remain compatibility entry points.

## Specialized guides

- [Architecture](architecture.md) — boundaries, layout, composition, and transports
- [Messaging](messaging.md) — event contracts, publishing, and listeners
- [Cross-module reads](cross-module-reads.md) — reads across domain boundaries
- [External integrations](external-integrations.md) — outbound providers and adapters
- [Versioning](versioning.md) — caller-facing contracts
- [API documentation](api.md) — executable HTTP requests
- [Platform](platform.md) — Erebor ownership and capabilities
- [Glossary](glossary.md) — terminology

[Context evaluation](context-evaluation.md) describes matched-task validation and is not implementation reading. Do not load this index or follow its links as a routine prerequisite.
