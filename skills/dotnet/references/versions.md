# .NET versions and what changed

Checked on 2026-12-31. Compare with `dotnet --info` and with the support table at dotnet.microsoft.com.

| Version | State | C# |
|---|---|---|
| .NET 11 | Newest, two years of support, since November 2026 | 15 |
| .NET 10 | Long support, three years, since November 2025 | 14 |
| .NET 9 and 8 | Support for both ended in November 2026 | 13, 12 |

A project on 8 or 9 gets no more security fixes. Say so once, and leave the upgrade as its own task.

## Changes that surprise

**From .NET 10**
- All of `ExecuteAsync` in a `BackgroundService` runs in the background. Before, the code up to the first `await` ran during start-up, and some applications used that to get ready. Put such code in an override of `StartAsync`.
- For endpoints known to be an API, cookie sign-in answers 401 or 403 instead of redirecting to the login page.
- Minimal APIs can check data annotations. It works only after `builder.Services.AddValidation()`. Without it, attributes on a request type do nothing there. The call finds types in its own assembly only.
- `System.Linq.AsyncEnumerable` is part of the framework. The older `System.Linq.Async` package can now cause ambiguous calls; remove it.

**From .NET 11**
- A host whose `BackgroundService` fails now throws from `RunAsync`, so the process ends with an error code. Before, it stopped with code 0 and the restart rule of the platform might not act.
- **Numbers can come out differently, without a warning.** `(decimal)1.23` gave 1.23 and now gives the exact value of the `double`, 1.22999…. `Math.Round(655.925, 2, MidpointRounding.AwayFromZero)` gave 655.93 and now gives 655.92. Before you upgrade code that handles money, search for casts from `double` to `decimal` and for `Math.Round` on a `double`, and write a test with real amounts.
- Form posts from another origin are refused with 400 by default in an application built with `WebApplication.CreateBuilder`. If the caller is one of yours, allow its origin in the CORS policy; do not switch the check off. Endpoints that take JSON are not affected.
- On x64 the processor has to support x86-64-v2, or the process does not start. Check old servers and emulated machines.
- Validation can be asynchronous.
- EF Core reports an error when you apply migrations and it finds none, often because the wrong assembly was set.
- C# 15 brings union types and closed hierarchies. Use them only if the project's `LangVersion` allows it and the team's code already does.

## JSON and null

`System.Text.Json` accepts `null` for a property that is not nullable, unless told otherwise. For a new API, switch the check on:

```csharp
options.RespectNullableAnnotations = true;
options.RespectRequiredConstructorParameters = true;
```

- The first does not notice a property that is *missing*. That needs `required`, or the second option for constructor parameters.
- It cannot see inside generics: a `List<string>` may still hold `null`.
- For an API already in use this is a change of behaviour. Ask first.

## Nullable in an old project

Turn it on file by file with `#nullable enable`. With EF Core, turning it on makes `string` columns required, and the next migration then changes them to `NOT NULL`. Look at that migration before anyone runs it.

## Smaller traps

- `HttpContext` must not be used after the request ends or from several threads. Copy the values you need first.
- A typed client inside a singleton loses the renewal of connections.
- Clients from `IHttpClientFactory` share cookies through the pooled handler. Turn cookies off, or manage your own client, when users must stay apart.
- Await a `ValueTask` once. For anything else call `AsTask()`.
- `ConfigureAwait(false)` belongs in general libraries. ASP.NET Core code does not need it.
