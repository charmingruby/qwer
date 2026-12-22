# Erebor capabilities

Use these entry points to find the public API for a task. Check the package
source and tests at the version pinned in your service's `go.mod` before
depending on a symbol or its behavior.

## Configuration and validation

| Capability | Public API | When to use |
| --- | --- | --- |
| Load typed configuration | `env.Load[T]` | Read environment variables into an application-owned configuration type at startup. |
| Validate a struct | `validator.Validate` | Validate tagged fields when the input did not pass through `httpx.ParseRequest`. |

## HTTP

| Capability | Public API | When to use |
| --- | --- | --- |
| Create a server | `httpx.NewServer` | Bootstrap an HTTP service and register routes on the returned router. |
| Run a server | `Server.Start` | Start accepting requests after routes and dependencies are wired. |
| Shut down a server | `Server.Close` | Close the server using a context with the application's shutdown deadline. |
| Configure an outbound client | `httpx.NewClient`, `WithBaseURL`, `WithHTTPClient` | Set up a client once for an external service, optionally supplying a base URL or your own standard-library client. |
| Make a typed outbound request | `httpx.Do[T]` | Send a request from an outbound adapter and decode the response into its transport type. |
| Parse a JSON request | `httpx.ParseRequest[T]` | Decode and validate a request DTO at the HTTP boundary. |
| Read a route parameter | `httpx.GetPathParam` | Extract a required parameter from the matched route. |
| Read a query parameter | `httpx.GetQueryParam` | Extract a required value from the URL query. |
| Return a successful JSON response | `httpx.WriteOKResponse` | Respond with HTTP 200 and a JSON body. |
| Return a created resource | `httpx.WriteCreatedResponse` | Respond with HTTP 201 and a JSON body. |
| Return an empty success response | `httpx.WriteEmptyResponse` | Respond with HTTP 204 when the endpoint has no body. |
| Return an invalid-request response | `httpx.WriteBadRequest` | Report a request error from the HTTP boundary. |
| Return an application error | `httpx.WriteErrorResponse`, `httpx.ErrorResponse` | Write an error after the application has selected its HTTP status and response fields. |

## PostgreSQL

| Capability | Public API | When to use |
| --- | --- | --- |
| Connect to PostgreSQL | `postgrex.Connect` | Open the database connection during application startup. |
| Prepare named statements | `postgrex.Prepare` | Prepare a repository's SQL queries for reuse by name. |
| Get a prepared statement | `Statements.Stmt` | Access a named statement directly when a typed helper does not cover the operation. |
| Read one row | `postgrex.One[T]` | Execute a named query expected to return one record. |
| Read multiple rows | `postgrex.Many[T]` | Execute a named query expected to return a collection. |
| Execute a statement | `postgrex.Exec` | Run a named statement whose result does not need to return a value. |
| Execute a returning statement | `postgrex.ExecReturning[T]` | Read a value returned by a statement, such as an inserted ID. |
| Run a transaction | `postgrex.RunInTx` | Group database operations within a transaction boundary selected by the application. |

## Logging

| Capability | Public API | When to use |
| --- | --- | --- |
| Initialize structured logging | `logging.InitLogger` | Create the application's logger at startup. |
| Attach a logger to a context | `logging.WithLogger` | Pass the logger through a context used by a request or operation. |
| Read the context logger | `logging.LoggerFromContext` | Retrieve the logger downstream without passing it through each function signature. |

## Discord

| Capability | Public API | When to use |
| --- | --- | --- |
| Create a bot | `discord.New` | Set up a Discord bot with its token and application options. |
| Register slash commands | `discord.WithCommands`, `api.Command` | Connect application handlers to slash commands. |
| Register a mention handler | `discord.WithMentionHandler`, `api.MentionHandler` | Respond to bot mentions when the application supports that interaction. |
| Scope command registration | `discord.WithCommandGuild` | Register commands in a specific Discord guild, such as a development guild. |
| Configure the error reply | `discord.WithErrorMessage` | Set the user-facing message for handler failures. |
| Configure outbound HTTP timeout | `discord.WithHTTPTimeout` | Bound Discord API requests. |
| Configure handler timeout | `discord.WithHandlerTimeout` | Bound command or mention processing. |
| Configure reply timeout | `discord.WithReplyTimeout` | Bound the time spent sending replies. |
| Listen for interactions | `Bot.Listen` | Run the bot until the application's context is cancelled or the bot exits. |

## AI

| Capability | Public API | When to use |
| --- | --- | --- |
| Initialize AIKit | `aikit.New` | Set up the shared runtime with the providers required by the application. |
| Create an OpenAI provider | `provider.NewOpenAI` | Configure an OpenAI integration with credentials supplied by the application. |
| Create a Google AI provider | `provider.NewGoogle` | Configure a Google AI integration with credentials supplied by the application. |
| Select a model | `Provider.Model` | Resolve a named model from the selected provider. |
| Run direct inference | `AIKit.Infer` | Request a model response when the application needs a single inference call. |
| Define a tool | `aikit.DefineTool` | Expose an application operation with typed input and output. |
| Define an agent | `aikit.DefineAgent` | Configure an agent with the model and tools needed for the task. |
| Run an agent | `Agent.Run` | Invoke a defined agent from application code. |
| Handle an agent HTTP request | `Agent.HandleHTTP` | Mount the agent's existing handler on an application-owned route. |
| Reference a defined agent | `Agent.Ref` | Access its Genkit agent reference when integrating with a Genkit API. |
| Select an embedding model | `Provider.Embedder` | Resolve the provider-level Genkit embedder reference. |
| Configure an embedding client | `aikit.NewEmbedder` | Set up the provider and model for producing embeddings. |
| Produce embeddings | `Embedder.Embed` | Convert input into embeddings through the configured client. |
| Configure an MCP server | `aikit.NewMCPServer` | Assemble the tools exposed by an MCP server. |
| Serve MCP over stdio | `MCPServer.RunStdio` | Expose MCP tools to a local client over standard input and output. |
| Serve MCP over HTTP | `MCPServer.HTTPHandler` | Mount a Streamable HTTP MCP handler in an application-owned server. |
