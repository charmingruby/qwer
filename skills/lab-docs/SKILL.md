---
name: lab-docs
description: Explain Lab architecture and engineering conventions, locate the relevant guides, and show how those conventions apply in a Lab service. Use for onboarding, design questions, and understanding existing code.
---

# Lab documentation

1. Start with the local [Lab guide index](references/lab/README.md) and use its task reading map to open only the governing sections. Read complete layer rules when assessing implementation conventions; consult examples when the shape is unclear. Reuse available, unchanged guidance in the same conversation, and reread after source changes, context loss, or uncertainty.
2. When the question concerns a specific service, read its `AGENTS.md` and relevant project docs. Inspect the code if the user asks how the convention is applied there.
3. Answer with links to the relevant guides and code. Identify service-specific decisions and any differences between the documented convention and the implementation.

Use `lab-impl` when the task requires a behavior change.

For HTTP API documentation and individual runnable requests, use [Executable API documentation](references/lab/api.md) and locate the service’s `api/` directory.
