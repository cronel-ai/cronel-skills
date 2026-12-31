---
name: go
description: Writes and reviews Go so that errors keep their cause, every goroutine ends, and nil interfaces and shared slices cause no surprises. Use it when you write or fix Go code, or when a Go service leaks goroutines, hangs, or fails only under load.
license: MIT
metadata:
  version: "1.1"
---

# Go

Go compiles code that leaks, races and drops errors. These are the places to look.

1. **Read `go.mod` first.** The `go` line decides the language, not only the installed toolchain. Loop variables are new on each pass only from `go 1.22` on. **Before you add a package or write a helper, read `references/versions.md`:** the standard library has grown, for example `uuid` in 1.27.
2. **Name what ends each goroutine.** Before you write `go`, answer two questions: who waits for it, and what stops it when the caller leaves early? The usual leak is a sender with no receiver left:
   ```go
   ch := make(chan result)            // first error returns, the other senders block for good
   ch := make(chan result, len(jobs)) // every sender can finish
   ```
   To stop a group at its first error, use `errgroup.WithContext` and pass *its* context to the work. That context is cancelled once `Wait` returns, so do not use it afterwards.
3. **Bring the context to the call that blocks:** `QueryContext`, `http.NewRequestWithContext`. Work that must outlive the request gets `context.WithoutCancel(ctx)` and its own timeout.
4. **Choose `%w` or `%v` for each error.** `%w` makes the inner error part of what callers may rely on. Use `%v` for a detail you want to be free to change. Log an error or return it, not both.
5. **Return a bare `nil` for "no error".**
   ```go
   var e *MyError
   return e   // as an error this is not nil
   return nil
   ```
6. **After `b := a[:n]`, both share memory.** `append(b, x)` can write into `a`. `a[:n:n]` makes `append` copy; `slices.Clone(a[:n])` separates them fully. Do this before you store part of a caller's slice.
7. **Keep `defer` out of loops.** It runs when the function returns, so a loop over files keeps them all open. Move the body into a function.
8. **Set the limits that are off by default.** The zero `http.Client` and `http.Server` wait without end. A `sql.DB` opens connections without limit and keeps only two when idle: set `SetMaxOpenConns` below what the database allows. After a `rows.Next()` loop, check `rows.Err()`.
9. **Wait for `Shutdown`.** `ListenAndServe` returns the moment `Shutdown` is *called*. If `main` ends then, open requests are cut off.

Then run both:

```
go vet ./...
go test -race ./...
```

`go test` runs only part of `go vet`; lost cancel functions and copied locks are not in that part. The race detector sees only code that ran, so test with several goroutines. For code that waits, use `testing/synctest` instead of `time.Sleep`.

Done when you can say for each new goroutine what ends it, and the race run includes a test that uses the code concurrently.
