Where the emphasis comes from: our own reviews of work done by coding agents. A recurring finding was: missing limits, time-outs or leaks.

| Claim | Source | Version | Checked |
|---|---|---|---|
| undici: 10 s to connect, 300 s for headers and between body pieces | https://github.com/nodejs/undici/blob/main/docs/docs/api/Client.md | current | 2026-12-31 |
| `axios`: `timeout` is 0 | https://github.com/axios/axios | 1.x | 2026-12-31 |
| `requests`: none, and a value counts silence | https://requests.readthedocs.io/en/latest/user/quickstart/ | current | 2026-12-31 |
| `httpx`: 5 s of silence | https://www.python-httpx.org/advanced/timeouts/ | current | 2026-12-31 |
| `aiohttp`: 300 s in total, 30 s for the socket | https://docs.aiohttp.org/en/stable/client_quickstart.html | current | 2026-12-31 |
| Go `Client.Timeout`: zero means none, and it covers the body | https://pkg.go.dev/net/http#Client | 1.27 | 2026-12-31 |
| Java: without `timeout` it blocks for ever | https://docs.oracle.com/en/java/javase/25/docs/api/java.net.http/java/net/http/HttpRequest.Builder.html | 25 | 2026-12-31 |
| .NET `HttpClient`: 100 s | https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpclient.timeout | current | 2026-12-31 |
| `reqwest`: none; `timeout` and `read_timeout` | https://docs.rs/reqwest/latest/reqwest/struct.ClientBuilder.html | current | 2026-12-31 |
| `URLSession`: 60 s and 7 days | https://developer.apple.com/documentation/foundation/urlsessionconfiguration | current | 2026-12-31 |
| gRPC sets no deadline | https://grpc.io/docs/guides/deadlines/ | current | 2026-12-31 |
| PostgreSQL time-outs default to 0 | https://www.postgresql.org/docs/current/runtime-config-client.html | 18 | 2026-12-31 |
| `transaction_timeout` | https://www.postgresql.org/docs/release/17.0/ | 17 | 2026-12-31 |
| `AbortSignal.timeout` gives `TimeoutError` and pauses with the page | https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static | current | 2026-12-31 |
| Python child processes and time-outs | https://docs.python.org/3/library/subprocess.html, and run on 3.14 | 3.14 | 2026-12-31 |
| Go `WaitDelay` | https://pkg.go.dev/os/exec#Cmd | 1.27 | 2026-12-31 |
| Node.js: children of children go on after a kill on Linux; `timeout` sends `SIGTERM` | https://nodejs.org/api/child_process.html | current | 2026-12-31 |
| Heap snapshot flags | https://nodejs.org/api/cli.html | current | 2026-12-31 |
| Search for "Detached" | https://developer.chrome.com/docs/devtools/memory-problems | current | 2026-12-31 |
| `compare_to` | https://docs.python.org/3/library/tracemalloc.html | 3.14 | 2026-12-31 |
| `python -m asyncio ps` and `pstree` | https://docs.python.org/3/whatsnew/3.14.html | 3.14 | 2026-12-31 |
| `goroutineleak` profile | https://go.dev/doc/go1.27 | 1.27, experiment in 1.26 | 2026-12-31 |
| `-diff_base` | https://github.com/google/pprof/blob/main/doc/README.md | current | 2026-12-31 |
| `GC.class_histogram`, `GC.heap_dump` | https://docs.oracle.com/en/java/javase/25/docs/specs/man/jcmd.html | 25 | 2026-12-31 |
| A small slice keeps the whole array alive | https://go.dev/blog/slices-intro | current | 2026-12-31 |
| `dotnet-gcdump` collects, reports and forces a full collection | https://learn.microsoft.com/dotnet/core/diagnostics/dotnet-gcdump | current | 2026-12-31 |
| `dotnet-counters`, `dotnet-dump` and `gcroot` for a leak | https://learn.microsoft.com/dotnet/core/diagnostics/debug-memory-leak | current | 2026-12-31 |
