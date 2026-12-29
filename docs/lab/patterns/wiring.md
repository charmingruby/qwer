## 5. Wiring entry points

`main` starts and stops the process and owns shared resources such as the database and transport servers. Each domain's `<domain>.go` constructs its repositories, transaction manager, adapters, and usecase. It passes that usecase to the domain's inbound handlers or public readers.

| Entry point | Where to configure it |
| --- | --- |
| HTTP | `main` creates the server and passes its router to the domain. `http/endpoint/endpoint.go` groups routes by version and binds verbs, handlers, and route middleware. |
| gRPC | `main` owns the gRPC server. The domain wires a handler backed by its usecase and registers the service before the server starts. Keep request mapping in the gRPC handler package. |
| Queue consumer | The domain returns its listeners. `main` connects each topic to the matching `Handle` and starts consumption under the process context. See the [listener registration](../messaging.md#wiring-in-main). |
| Cross-domain read | The producer's composition root constructs its public reader. The consumer takes it through its own port. See [cross-domain reads](../cross-module-reads.md). |

**Rules:**

- ✅ One composition root per module, with constructors for its transports and public readers as needed.
- ✅ Concrete repository + client adapters wired here.
- ❌ No wiring in usecases — declarative, top-down.

## Examples

Read the [complete examples](examples/wiring.md) when introducing an unfamiliar structure, when local code does not resolve the implementation shape, or when uncertain.
