# PostgreSQL

Connect with `store/postgrex` and prepare named SQL statements. Repositories own the SQL and callers choose transaction boundaries.

| Capability | Public API | When to use |
| --- | --- | --- |
| Connect to PostgreSQL | `postgrex.Connect` | Open the database connection during application startup. |
| Connect to a PostgreSQL test database | `postgrex.ConnectContainer` | Apply migrations and open a connection for integration tests. |
| Prepare named statements | `postgrex.Prepare` | Prepare a repository's SQL queries for reuse by name. |
| Get a prepared statement | `Statements.Stmt` | Access a named statement directly when a typed helper does not cover the operation. |
| Read one row | `postgrex.One[T]` | Return a single row as `*T` or `(nil, nil)` when no row matches. |
| Read multiple rows | `postgrex.Many[T]` | Return rows as `[]T` or an empty slice when no rows match. |
| Execute a statement | `postgrex.Exec` | Run a named statement whose result does not need to return a value. |
| Execute a returning statement | `postgrex.ExecReturning[T]` | Read a value returned by a statement, such as an inserted ID. |
| Run a transaction | `postgrex.RunInTx` | Group database operations within a transaction boundary selected by the application. |

The query helpers bound reads with `DefaultReadTimeout` and writes with `DefaultWriteTimeout`. Looking up a missing statement returns `postgrex.ErrQueryPreparation`.
