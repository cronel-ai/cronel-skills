# Error traps by language

## JavaScript and TypeScript

- `fetch` fulfils on 404 and 500. Check `response.ok` before you read the body.
- `return save()` inside `try` leaves the block before the promise fails, so `catch` never runs. Write `return await save()`.
- `items.forEach(async …)` waits for nothing and loses every error. Use `for … of` with `await`, or `Promise.all` over `map`.
- `Promise.all` rejects on the first failure while the other calls go on. Abort them with a shared signal, or use `Promise.allSettled` when you need every outcome.
- A rejection nobody handles ends a Node.js process (default since 15). In a browser it is one line in the console.
- Keep the first error: `throw new Error("could not load invoice 42", { cause: error })`.

## Python

- `asyncio.CancelledError` is not an `Exception` since 3.8, so `except Exception` lets it pass. A bare `except:` or `except BaseException` does not. Clean up, then `raise`.
- `return`, `break` or `continue` in `finally` throws the active exception away. Since 3.14 the compiler warns about it.
- `asyncio.create_task(work())` without keeping the result: the loop holds only a weak reference, so the task can vanish half way, and its error is seen late or not at all. Use a `TaskGroup`, or keep the task in a set.
- `raise InvoiceError(number) from error` keeps the cause.

## Go

- `fmt.Errorf("load invoice %s: %w", id, err)` keeps the chain for `errors.Is`. `%v` cuts it.
- After writing a file, the error of `Close` counts. A bare `defer f.Close()` drops it:
  ```go
  defer func() { err = errors.Join(err, f.Close()) }() // err is a named result
  ```
- A function that returns a nil `*MyError` as `error` returns something that is not `nil`. Return a plain `nil`.
- `result, err := …` in an inner block makes a new `err`. The outer one stays `nil`.

## Java and Kotlin

- When `InterruptedException` is thrown, the interrupted status is cleared. If you do not pass it on, call `Thread.currentThread().interrupt()`.
- In a coroutine, `catch (e: Exception)` and `runCatching` also catch `CancellationException`, so the coroutine goes on after it was cancelled. Rethrow it first:
  ```kotlin
  } catch (e: CancellationException) {
      throw e
  } catch (e: IOException) {
      showOffline()
  }
  ```

## Rust

- `.ok()`, `let _ =` and `unwrap_or_default()` each drop the reason. Search for all three.
- A `BufWriter` that is dropped ignores the error of its last write. Call `flush()?` at the end.
- `?` inside a loop stops at the first bad item. Decide whether the others should still run, and report the ones that failed.

## PHP

- `catch (Exception $e)` misses a `TypeError` or `DivisionByZeroError`; those are an `Error`. Only `Throwable` covers both. Use it at the edge, not in the middle.
- `json_decode` gives `null` for broken text and for the text `null`. Pass `JSON_THROW_ON_ERROR`. Many older functions give `false` and a warning, such as `file_get_contents`: compare with `=== false`.
- `return` in `finally` drops the exception. Deprecated since 8.6.
- Laravel's `Http` client does not throw on 404 or 500. Add `->throw()`.

## Ruby

- A bare `rescue` takes `StandardError`, so also a `NoMethodError` from a typing mistake. Name the class. `rescue Exception` also stops `exit` and Ctrl+C.
- `value = load rescue nil` hides every one of them in half a line.
- An explicit `return` in `ensure` drops the exception.
- In Rails, `save`, `update` and `destroy` answer `false`. In a job or a transaction use `save!`.

## Elixir

- `{:error, reason}` that nobody matches is a swallowed error. Write `{:ok, order} = save(order)`, or a `with` whose `else` does not turn unknown errors into `:ok`.
- `Repo.transaction` with a function commits also when the function returns `{:error, _}`. `Repo.transact` (Ecto 3.13) rolls back.

## SQL

- In PostgreSQL an error puts the whole transaction into an aborted state. For the server, a `commit` after it is no error: it rolls back. Code that caught the error and went on believes that the data is saved. Roll back yourself, or put the risky statement behind a `savepoint`.
