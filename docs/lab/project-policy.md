# Project policy

The root `lab.yaml` declares project-specific settings. Read it before planning changes and apply the sections relevant to the task alongside the project's documented instructions and the [Lab guides](./README.md).

## Testing

```yaml
testing:
  usecase: true
  delivery: true
  repository: false
```

Each value is a boolean. When a layer is enabled, add or update focused tests there for changed behavior that the layer owns. Reuse existing coverage when it already proves the outcome. When a layer is disabled, skip adding or updating tests dedicated to that layer unless the task explicitly requests them. Keep running the existing tests required to verify the change.

If the manifest or its `testing` section is absent, follow the project's documented test policy and the applicable QWER conventions. A declared `testing` section must provide all three flags. If a flag is missing or its value is invalid, report the problem and follow the documented policy for that layer.

See [Testing](./testing.md) for behavior to cover, test placement, and verification. See [Coding patterns](./coding-patterns.md) for implementation conventions.
