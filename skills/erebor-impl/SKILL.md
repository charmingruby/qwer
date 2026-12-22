---
name: erebor-impl
description: Implement or fix reusable infrastructure in Erebor. Use when changing an Erebor package, extending its public API, or adding a reusable provider integration.
---

# Erebor implementation

1. Read Erebor's `AGENTS.md` and the bundled [Erebor guides](references/erebor/README.md). Identify the capability and the package that owns it.
2. Use the [capability guide](references/erebor/capabilities.md) to find the relevant public APIs. Check package documentation, tests, and relevant callers for existing support. Keep application-specific behavior in the consumer.
3. Implement the smallest change that meets the need. Preserve public behavior unless the requested change requires otherwise. Update package documentation and add focused coverage for changed behavior.
4. Run the checks in the [testing guide](references/erebor/testing.md) and report the results. Identify any consumer changes needed after publication. Create or push a release tag only when requested.
