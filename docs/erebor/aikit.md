# AI

Register providers with AIKit for inference, agents, embeddings, and serving tools over MCP.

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
