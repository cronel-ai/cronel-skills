---
name: dotnet
description: Writes and reviews C# and ASP.NET Core code that never blocks on async work, stops when it is cancelled, uses the right service lifetimes and keeps EF Core queries small. Use it when you build, fix or upgrade a .NET application, or when one slows down under load or reports a disposed context.
license: MIT
metadata:
  version: "1.1"
---

# .NET

The usual .NET bugs pass on one machine with one user. They appear with load, with a second request, or in production settings.

1. **Read the versions:** `TargetFramework`, `global.json`, `Nullable`, and the warnings the build already treats as errors. **On .NET 10 or later, read `references/versions.md` before you add a package, a background service or validation.**
2. **Async all the way up.** `.Result`, `.Wait()` and `.GetAwaiter().GetResult()` hold a thread, and under load the pool runs out. `async void` is for event handlers only: its exception ends the process. `items.Select(async ...)` starts nothing until it is enumerated, and enumerating twice runs it twice. Put `ToArray()` before `Task.WhenAll`.
3. **Take a `CancellationToken` and pass it on, to the last call.** In a minimal API or a controller action, add the parameter and the framework fills it. Two exceptions:
   - Work that must finish once it has begun, such as recording a payment that was already made, does not get the request's token.
   - `OperationCanceledException` after the caller left is not an error. Do not log it as one, and do not swallow it in a wide `catch`.
4. **Check lifetimes.** A singleton that takes a scoped service, such as a `DbContext`, keeps it for the life of the application. The built-in check runs only in Development. Turn it on everywhere:
   ```csharp
   builder.Host.UseDefaultServiceProvider(o => { o.ValidateScopes = true; o.ValidateOnBuild = true; });
   ```
   A `BackgroundService` is a singleton: create a scope with `IServiceScopeFactory` for each piece of work. Do not dispose services that the container gave you.
5. **EF Core:** one `DbContext` does one thing at a time, so no `Task.WhenAll` over queries on the same context. For reading, select into a DTO. See `references/ef-core.md`.
6. **HttpClient:** neither a new one per call nor a plain static one. Use `IHttpClientFactory`, or one long-lived client with `PooledConnectionLifetime` set. A typed client inside a singleton loses the renewal of connections. The standard resilience handler retries `POST` too; call `DisableForUnsafeHttpMethods()` on its retry options.
7. **Nullable types are a promise to the compiler only.** JSON can put `null` into a `string` property. Mark it `required` *and* validate at the edge. Each null-forgiving mark needs a reason you could say aloud.
8. **Settings:** bind options with validation and `ValidateOnStart()`, so a missing value stops the start and not the first request.

Then:

```
dotnet build -warnaserror
dotnet test
```

If old warnings make the first one fail, compare with the state before your change and add none.

Done when no new code blocks on a task, each new async call has a token or a reason not to, and the queries you touched were read as SQL.
