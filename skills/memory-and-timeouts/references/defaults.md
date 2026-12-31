# Time-outs you get when you set none

Checked at the end of 2026. Look at the version in the project before you rely on a number.

| Client | Default | What it counts |
|---|---|---|
| Node.js `fetch` (undici) | 10 s to connect, 300 s for headers, 300 s for body | The body limit is the pause between two pieces, not the whole |
| Browser `fetch` | Set by the browser | Pass a signal yourself |
| `axios` | None (`timeout: 0`) | |
| Python `requests` | None | A value you set is for connecting and for silence, not for the whole call |
| Python `httpx` | 5 s | Silence on the network |
| Python `aiohttp` | 300 s in total, 30 s to connect a socket | The whole call |
| Go `http.Client`, `http.DefaultClient` | None | `Timeout` covers the whole call, the body too |
| Java `HttpRequest` | None | |
| .NET `HttpClient` | 100 s | |
| Rust `reqwest` | None | `timeout` covers the whole call; `read_timeout` covers silence |
| Apple `URLSession` | 60 s without data, 7 days for the whole | Two settings: `timeoutIntervalForRequest` and `timeoutIntervalForResource` |
| gRPC | No deadline | Set one per call |
| PostgreSQL statement, lock and idle transaction | None (all `0`) | See below |

## A limit for the whole call

```js
const signal = AbortSignal.any([AbortSignal.timeout(8_000), request.signal]);
const response = await fetch(url, { signal });
const data = await response.json();   // still under the same limit
```

The error is named `TimeoutError` when the time ran out and usually `AbortError` when the caller left. Treat them differently: the first is worth a retry, the second is not. In a browser the clock of `AbortSignal.timeout` stops while the page is suspended.

```go
ctx, cancel := context.WithTimeout(ctx, 8*time.Second)
defer cancel()
req, err := http.NewRequestWithContext(ctx, http.MethodGet, url, nil)
```

```python
async with asyncio.timeout(8):          # 3.11 and later
    response = await client.get(url)
```

With `requests` there is no whole limit. Stream the body and check the clock yourself, or use a client that has one.

## PostgreSQL

Set these for the role or the connection of the program. Setting them for the whole server also hits backups and maintenance.

- `statement_timeout`: one statement.
- `lock_timeout`: waiting for a lock. Set it before every schema change on a live table.
- `idle_in_transaction_session_timeout`: a program that opened a transaction and then waits for something else.
- `transaction_timeout`: the whole transaction, since version 17.

## Child processes

- Python: `subprocess.run(…, timeout=30)` ends the child but not the programs that the child started.
- Python: after `communicate(timeout=…)` runs out, the child is still alive. Kill it, then call `communicate()` again.
- Go: `exec.CommandContext` ends the child, but `Wait` can go on for as long as a grandchild holds the output open. Set `cmd.WaitDelay`.
- Node.js: `timeout` sends `SIGTERM`, which a program can ignore. On Linux, its own children go on.
- Any language: read the output while the program runs. If you wait for the end first, a full pipe stops the program and the time-out fires.
