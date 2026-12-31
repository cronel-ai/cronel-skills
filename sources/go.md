| Claim | Source | Version | Checked |
|---|---|---|---|
| Newest version and support rule | https://go.dev/doc/devel/release | 1.27.5 | 2026-12-31 |
| Loop variables per iteration, decided by the `go` line | https://go.dev/doc/go1.22, https://go.dev/wiki/LoopvarExperiment | 1.22 | 2026-12-31 |
| Timers and tickers are collected without `Stop` | https://go.dev/doc/go1.23 | 1.23 | 2026-12-31 |
| `T.Context`, `omitzero`, `os.Root`, `tool` directives | https://go.dev/doc/go1.24 | 1.24 | 2026-12-31 |
| `WaitGroup.Go`, `testing/synctest`, `CrossOriginProtection`, container-aware `GOMAXPROCS`, `hostport` check | https://go.dev/doc/go1.25 | 1.25 | 2026-12-31 |
| The function given to `WaitGroup.Go` must not panic | https://pkg.go.dev/sync#WaitGroup.Go | 1.27 | 2026-12-31 |
| `errors.AsType`, `new(expr)`, `go fix` modernizers, `go mod init` version | https://go.dev/doc/go1.26 | 1.26 | 2026-12-31 |
| Generic methods, json/v2 and its strictness, error texts, `uuid`, `goroutineleak`, `stdversion` in `go test`, `%w` check, `asynctimerchan` removed, `NewTestServer` | https://go.dev/doc/go1.27 | 1.27 | 2026-12-31 |
| `go fix -diff` prints a patch only | https://github.com/golang/go/blob/release-branch.go1.27/src/cmd/go/alldocs.go | 1.27 | 2026-12-31 |
| `go test` runs a subset of vet without `lostcancel` and `copylocks` | https://github.com/golang/go/blob/release-branch.go1.27/src/cmd/go/internal/test/test.go | 1.27 | 2026-12-31 |
| `errgroup` context is cancelled at the first error or when `Wait` returns | https://pkg.go.dev/golang.org/x/sync/errgroup#WithContext | current | 2026-12-31 |
| A nil pointer in an interface is not nil | https://go.dev/doc/faq#nil_error | current | 2026-12-31 |
| Wrapping with `%w` makes the error part of the API | https://go.dev/blog/go1.13-errors | current | 2026-12-31 |
| `defer` runs when the function returns; arguments are evaluated at once; full slice expressions | https://go.dev/ref/spec | 1.27 | 2026-12-31 |
| Zero timeouts mean no timeout | https://pkg.go.dev/net/http#Client, https://pkg.go.dev/net/http#Server | 1.27 | 2026-12-31 |
| `Rows.Err` tells an error from the end of the rows | https://pkg.go.dev/database/sql#Rows.Next | 1.27 | 2026-12-31 |
| The race detector finds only races that run, and needs cgo | https://go.dev/doc/articles/race_detector | current | 2026-12-31 |
| `uuid.New`, `uuid.NewV7`, `UUID.String` in the standard library | https://pkg.go.dev/uuid | 1.27 | 2026-12-31 |
| `SetMaxOpenConns` is unlimited by default, two idle connections | https://pkg.go.dev/database/sql#DB.SetMaxOpenConns, https://pkg.go.dev/database/sql#DB.SetMaxIdleConns | 1.27 | 2026-12-31 |
| `Shutdown`: serving returns at once, the program has to wait; hijacked connections; `RegisterOnShutdown` | https://pkg.go.dev/net/http#Server.Shutdown | 1.27 | 2026-12-31 |
| `ReverseProxy.Director` deprecated in favour of `Rewrite` | https://go.dev/doc/go1.26 | 1.26 | 2026-12-31 |
