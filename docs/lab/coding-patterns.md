# Coding Patterns

Read [common rules](patterns/common.md) and the rules for every affected layer. All layer rules are required; examples are loaded when introducing an unfamiliar structure, local code does not resolve the shape, or application is uncertain. Expand the readings before editing a newly affected layer. The [Lab reference](https://github.com/charmingruby/lab/tree/main/internal/ticket) remains the architectural source of truth.

## Module layout

See [module layout and additional transports](patterns/layout.md) for layout changes.

## Readability

See [common rules](patterns/common.md#readability).

## Constructors

See [common rules](patterns/common.md#constructors).

## 1. Model

Read [model rules](patterns/model.md); [examples](patterns/examples/model.md) are available separately.

## 2. Repository (golden source, concrete)

Read [repository rules](patterns/repository.md); [examples](patterns/examples/repository.md) include helper semantics and transaction assembly.

## 3. usecase

Read [usecase rules](patterns/usecase.md); [examples](patterns/examples/usecase.md) cover construction, creation, reads, and transactions.

## 4. http/endpoint

Read [endpoint rules](patterns/endpoint.md); [examples](patterns/examples/endpoint.md) cover route registration and request/response mapping.

## 5. Wiring entry points

Read [wiring rules](patterns/wiring.md); [examples](patterns/examples/wiring.md) cover process startup and module registration.

## 6. Tests for a feature

Read [Testing](testing.md) and [project policy](project-policy.md#testing). [Reference tests](patterns/testing.md) illustrate the placement and coverage.
