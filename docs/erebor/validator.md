# Validation

Validate tagged struct fields at an input boundary. Business rules belong to the application.

| Capability | Public API | When to use |
| --- | --- | --- |
| Validate a struct | `validator.Validate` | Validate tagged fields when the input did not pass through `httpx.ParseRequest`. |
