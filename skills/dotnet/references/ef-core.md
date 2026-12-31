# EF Core

Checked on 2026-12-31 with EF Core 11 and 10. Look up the project's version in its package references.

## Read the SQL

`query.ToQueryString()` shows it, or set the log category `Microsoft.EntityFrameworkCore.Database.Command` to `Information`. Look for:

- **One query per row.** With lazy-loading proxies, a loop over a navigation property does this quietly. Use a projection with `Select`, or `Include`.
- **Rows multiplied.** Two sibling collections in `Include` give every combination of both. Use `AsSplitQuery()`. It sends several queries, so data can change in between. EF Core 11 then throws `DbQueryConcurrencyException`, where older versions quietly left children out: try again, or read inside a snapshot transaction. With `Skip` and `Take`, sort by something unique; before EF Core 10 a sort that was not unique could give wrong rows.
- **Filtering in memory.** `AsEnumerable()` or `ToList()` before `Where` loads the table.
- **A list in `Contains`.** From EF Core 10 each value becomes its own parameter. A query that was tuned for the older form may get another plan.

## Tracking

- Read only: `AsNoTracking()`, or a projection, which needs no tracking when it returns no entity.
- Without tracking, the same row can appear as several objects. If the graph needs one object per row, use `AsNoTrackingWithIdentityResolution()`.
- `Update(entity)` on an object from the outside marks every column as changed. It overwrites columns the caller did not send, and lets a caller set columns they should not. Load the entity and copy the allowed fields.

## Writing

- `ExecuteUpdateAsync` and `ExecuteDeleteAsync` run at once, not at `SaveChanges`. They ignore loaded entities, which stay stale, and they do not check concurrency tokens. Several of them, or one together with `SaveChanges`, need a transaction you open yourself.
- With retry on failure turned on, a transaction of your own must run inside the strategy:

  ```csharp
  var strategy = db.Database.CreateExecutionStrategy();
  await strategy.ExecuteAsync(async () =>
  {
      await using var tx = await db.Database.BeginTransactionAsync(ct);
      // read, change, SaveChangesAsync(ct)
      await tx.CommitAsync(ct);
  });
  ```

  The whole block can run twice. Keep mails and calls to other services out of it, and load entities inside it.
- Two people editing one row: add a concurrency token and handle `DbUpdateConcurrencyException`. Without it the last one wins.

## Migrations

- Read the generated file. A renamed property often becomes a dropped column and a new one, and the data is gone. Write `RenameColumn` instead.
- Do not add `Migrate()` to the start of the application by habit. From EF Core 9 a lock keeps several instances apart, but the application then needs the right to change the schema, and a failed migration stops the start. Prefer a script (`dotnet ef migrations script --idempotent`) or a bundle, run as a step of the deployment.
- Ask before you run a migration against a database you did not create.

## Tests

The in-memory provider has no real SQL, no transactions and no constraints. The EF team advises against it. Test against the same database engine as in production, in a container. SQLite in memory is closer, but differs in types and in case-sensitive comparison.

## Parallel work

One context per unit of work. For parallel queries, or in Blazor Server, take contexts from `IDbContextFactory<T>` and dispose each one yourself.
