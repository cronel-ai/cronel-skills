Where the emphasis comes from: our own reviews of work done by coding agents. A recurring finding was: a swallowed error or a missing error path.

| Claim | Source | Version | Checked |
|---|---|---|---|
| `Retry-After` holds a date or a number of seconds | https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3 | June 2022 | 2026-12-31 |
| `fetch` does not reject on 404 or 504 | https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch | current | 2026-12-31 |
| `return` in `try` lets a rejection past `catch`; `return await` does not | run on Node.js | 25.2 | 2026-12-31 |
| `Promise.all` rejects with the first rejection | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all | current | 2026-12-31 |
| Unhandled rejections are thrown by default | https://nodejs.org/api/cli.html#--unhandled-rejectionsmode | since 15 | 2026-12-31 |
| `CancelledError` is a `BaseException` | https://docs.python.org/3/library/asyncio-exceptions.html | since 3.8 | 2026-12-31 |
| Warning for `return`, `break`, `continue` in `finally` | https://docs.python.org/3/whatsnew/3.14.html | 3.14 | 2026-12-31 |
| The event loop holds weak references to tasks | https://docs.python.org/3/library/asyncio-task.html | 3.14 | 2026-12-31 |
| A typed nil in an `error` is not nil | https://go.dev/doc/faq#nil_error | current | 2026-12-31 |
| `%w` wraps for `errors.Is` | https://pkg.go.dev/fmt#Errorf | current | 2026-12-31 |
| `InterruptedException` clears the interrupted status | https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html | 25 | 2026-12-31 |
| Do not consume `CancellationException` | https://developer.android.com/kotlin/coroutines/coroutines-best-practices | current | 2026-12-31 |
| `runCatching` catches every `Throwable` | https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/run-catching.html | current | 2026-12-31 |
| A dropped `BufWriter` ignores errors | https://doc.rust-lang.org/std/io/struct.BufWriter.html | current | 2026-12-31 |
| After an error, `commit` rolls the transaction back | https://www.postgresql.org/docs/current/tutorial-transactions.html | 18 | 2026-12-31 |
| `Throwable` covers `Error` and `Exception` | https://www.php.net/manual/en/class.throwable.php | 8.6 | 2026-12-31 |
| `json_decode` gives `null` for broken text; `JSON_THROW_ON_ERROR` | https://www.php.net/manual/en/function.json-decode.php | 8.6 | 2026-12-31 |
| `return` in `finally` is deprecated in PHP | https://www.php.net/manual/en/migration86.deprecated.php and the `UPGRADING` file of 8.6 | 8.6 | 2026-12-31 |
| Laravel's client does not throw on 4xx and 5xx | https://laravel.com/docs/13.x/http-client | 13 | 2026-12-31 |
| A bare `rescue` takes `StandardError` | https://docs.ruby-lang.org/en/4.0/syntax/exceptions_rdoc.html | 4.0 | 2026-12-31 |
| `return` in `ensure` drops the exception; `rescue` lets `Interrupt` through | run on Ruby | 2.6.10 | 2026-12-31 |
| `save` gives `false`, `save!` raises | https://guides.rubyonrails.org/active_record_validations.html | 8.1 | 2026-12-31 |
| `Repo.transact` rolls back on `{:error, _}`; `Repo.transaction` is deprecated | https://hexdocs.pm/ecto/Ecto.Repo.html | 3.15 | 2026-12-31 |
