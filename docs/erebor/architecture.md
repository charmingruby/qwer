# Architecture

Erebor owns reusable infrastructure. Consumers own business rules, application
configuration and wiring, and adapters that translate domain contracts to library
primitives.

## Package boundaries

Start with the package that already owns the capability. Read its package
documentation, exported API, and tests before adding a helper or a new package.
Keep provider-specific behavior in the package that integrates the provider.
Keep application types and dependencies out of reusable packages.

## Public API

Check callers before changing a public signature, default, or error behavior.
Preserve existing behavior for callers unless the task requires a change.
Document changes to exported behavior alongside the affected package, and include
migration guidance when callers need to change.

Lab consumes published versions of Erebor. See the
[Lab infrastructure guide](https://github.com/charmingruby/qwer/blob/main/docs/lab/platform.md#capability-checklist) for reuse
decisions from the service side.
