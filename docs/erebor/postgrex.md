# PostgreSQL

Connect with `store/postgrex` and prepare named SQL statements. Repositories own the SQL and callers choose transaction boundaries.

| Capability | Public API | When to use |
| --- | --- | --- |
| Connect to PostgreSQL | `postgrex.Connect` | Open the database connection during application startup. |
| Connect to a PostgreSQL test database | `postgrex.ConnectContainer` | Apply migrations and open a connection for integration tests. |
| Prepare named statements | `postgrex.Prepare` | Prepare a repository's SQL queries for reuse by name. |
| Get a prepared statement | `Statements.Stmt` | Access a named statement directly when a typed helper does not cover the operation. |
| Read one row | `postgrex.One[T]` | Execute a named query expected to return one record. |
| Read multiple rows | `postgrex.Many[T]` | Execute a named query expected to return a collection. |
| Execute a statement | `postgrex.Exec` | Run a named statement whose result does not need to return a value. |
| Execute a returning statement | `postgrex.ExecReturning[T]` | Read a value returned by a statement, such as an inserted ID. |
| Run a transaction | `postgrex.RunInTx` | Group database operations within a transaction boundary selected by the application. |

## Integration tests

```go
db := postgrex.ConnectContainer(t, "lab_test", "db/migration")
```

The migrations directory is relative to the calling Go module. The helper starts PostgreSQL 16, applies migrations, and returns an open connection. Test cleanup closes the connection and terminates the container.

When `TEST_DATABASE_URL` is set, use a database dedicated to tests. The helper applies migrations to that database and truncates the public tables before and after the test, preserving `schema_migrations`.
