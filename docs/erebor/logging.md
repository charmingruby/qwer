# Logging

Initialize a structured logger and pass it through the context of a request or operation.

| Capability | Public API | When to use |
| --- | --- | --- |
| Initialize structured logging | `logging.InitLogger` | Create the application's logger at startup. |
| Attach a logger to a context | `logging.WithLogger` | Pass the logger through a context used by a request or operation. |
| Read the context logger | `logging.LoggerFromContext` | Retrieve the logger downstream without passing it through each function signature. |
