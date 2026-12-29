## 2. Repository (golden source, concrete)

The golden source in `internal/<domain>/repository/`. No interface, no subpackage per provider.

**Rules:**

- ✅ Name the concrete type `<Entity>Repository`, its constructor `New<Entity>Repository`, and its file `<entity>_repository.go`. Use the aggregate name when it is the unit of persistence. A repository with an independent responsibility may use a name that describes that responsibility. Name methods by business meaning.
- ✅ The repository imports exactly one Erebor store toolkit (currently `github.com/charmingruby/erebor/store/postgrex`); the golden source stays concrete.
- ✅ Declare each prepared query name as a Go constant. Reference the same constant as the key in the repository's `map[string]string` and in the execution call. Put the SQL in the map values and prepare the map in the constructor.
- ✅ The constructor takes the store's querier (for SQL, `postgrex.Querier`), so the same repository works over a pool or a transaction.
- ✅ Methods delegate to the store helpers (for SQL, `postgrex.One[T]`, `Many[T]`, `Exec`, `ExecReturning`).
- ✅ All methods take `context.Context` first and return the model or count.
- ✅ Map full records directly to the tagged model when the stored shape matches it. See [model rules](model.md#1-model).
- ✅ Not-found returns `(nil, nil)`.
- ❌ No interface for the golden source — usecases take the concrete repository.
- ❌ No per-method timeout boilerplate — the helpers already bound reads and writes.
- ❌ No repository interface for a second database — a new system of record means a toolkit in Erebor plus a new concrete repository in Lab.

## Examples

Read the [complete examples](examples/repository.md) when introducing an unfamiliar structure, when local code does not resolve the implementation shape, or when uncertain.
