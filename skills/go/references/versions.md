# What changed in recent Go versions

Checked on 2026-12-31, when 1.27 was the newest version. A major version is supported until two newer ones exist. See the list at go.dev/doc/devel/release and compare it with `go version` and the `go` line in `go.mod`.

Do not raise the `go` line as a side effect of another task. It changes behaviour, and it is a decision for the people who own the module.

| From | What you can use | What to watch |
|---|---|---|
| 1.22 | `for i := range 10`; a new loop variable on each pass | Modules with an older `go` line keep the shared variable. Leave their `x := x` lines alone. |
| 1.23 | Unused timers and tickers are collected without `Stop` | The advice to avoid `time.After` in a loop because it leaks is out of date for these modules. |
| 1.24 | `t.Context()`, cancelled before cleanup runs; the `omitzero` JSON tag; `os.Root` to keep file access inside one folder; `tool` lines in `go.mod` | `omitempty` never left out a zero `time.Time`. `omitzero` does. |
| 1.25 | `wg.Go(f)`; `testing/synctest`; `http.CrossOriginProtection` | On Linux, `GOMAXPROCS` follows the container's CPU limit. A library that did this can go. `f` in `wg.Go(f)` must not panic. |
| 1.26 | `errors.AsType[*MyError](err)`; `new(expr)` for a pointer to a value; `go fix` with modernizers | `go mod init` writes the version before the installed one. |
| 1.27 | Methods with their own type parameters; `encoding/json/v2`; package `uuid`; the `goroutineleak` profile; `httptest.NewTestServer` for `synctest` | See below. |

## 1.27 in more detail

- `encoding/json` now runs on the v2 code. Results stay the same, but the text of its errors may differ. A test that compares error text can fail; compare the type.
- `encoding/json/v2` is stricter: it refuses duplicate names and invalid UTF-8. Moving to it is a change of behaviour, not a clean-up.
- `go test` now reports standard library symbols that are newer than the `go` line allows.
- `go vet` reports `%w` with a pointer to a type that is itself an error. `errors.Is` and `errors.As` would miss it.
- Generic methods cannot satisfy an interface.
- `import "uuid"`, then `uuid.New().String()`; `uuid.NewV7()` for ids that sort by time. No package from outside is needed any more.
- The `asynctimerchan` setting is gone. A module that still sets it to the old value does not build.

## Finding a leak

With 1.27, a server that imports `net/http/pprof` has a leak profile:

```
go tool pprof http://localhost:6060/debug/pprof/goroutineleak
```

It lists goroutines that can never wake up again. It misses those blocked on something a global variable still reaches. For these, compare two `goroutine` profiles taken some minutes apart under the same load. Keep the pprof port off the public network.

## Bringing old code up to date

`go fix -diff ./...` prints what the modernizers would change and writes nothing. Look at it first. Apply it as its own commit, apart from the task.

## Small traps that remain

- `defer f(x)` evaluates `x` at once. Use a closure when the value is set later, for example to add to a named error result.
- `fmt.Sprintf("%s:%d", host, port)` breaks for IPv6. Use `net.JoinHostPort`.
- `Shutdown` does not close or wait for WebSockets and other hijacked connections. Register your own clean-up with `RegisterOnShutdown`.
- `httputil.ReverseProxy.Director` is deprecated from 1.26: a client can make the proxy drop a header that `Director` added. Use `Rewrite`.
- A map that is written by one goroutine and read by another is a race even when the keys differ.
- `recover` works only in the goroutine that panicked. A panic in a goroutine you started ends the whole program.
- The race detector needs cgo, and outside macOS a C compiler too. A slim CI image may lack both.
