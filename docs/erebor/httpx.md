# HTTP

Set up HTTP servers and clients, parse requests, and write responses. The application owns routes and error mapping.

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

Parse a tagged request DTO in the versioned handler method on the application's `Endpoint` struct. `ParseRequest` writes the HTTP 400 response when decoding or validation fails.

```go
type PreviewTicketV1Request struct {
	Title string `json:"title" validate:"required"`
}

func (e *Endpoint) PreviewTicketV1(w http.ResponseWriter, r *http.Request) {
	request, err := httpx.ParseRequest[PreviewTicketV1Request](w, r)
	if err != nil {
		return
	}

	httpx.WriteOKResponse(w, request)
}
```
