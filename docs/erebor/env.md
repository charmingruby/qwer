# Environment configuration

Load typed application configuration from environment variables at startup.

| Capability | Public API | When to use |
| --- | --- | --- |
| Load typed configuration | `env.Load[T]` | Read environment variables into an application-owned configuration type at startup. |

An application can load `PORT` into its own config and default to `4000`.

```go
import "github.com/charmingruby/erebor/env"

type Config struct {
	Port string `env:"PORT" envDefault:"4000"`
}

func Load() (*Config, error) {
	return env.Load[Config]()
}
```
