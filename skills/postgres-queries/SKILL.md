---
name: postgres-queries
description: Writes and speeds up PostgreSQL queries by reading the real plan, choosing the right index and avoiding locks on a live table. Use it when a query is slow, a list needs paging, or you add an index or write SQL for a table that will grow.
license: MIT
metadata:
  version: "1.1"
---

# PostgreSQL queries

The plan tells you what is slow. The size of the data decides the plan, so a query that is fast on ten rows proves nothing.

1. **Look first.** Read the table's columns, indexes and constraints (`\d table_name`) and the server version (`select version()`). Ask how many rows it has in production, or read the estimate in `pg_class.reltuples`.
2. **Get the real plan** on data of a realistic size:
   ```sql
   begin;
   explain (analyze, buffers) <the query with real values>;
   rollback;
   ```
   `analyze` runs the statement. Without the transaction, an `update` or `delete` would really happen. To read it, open `references/plans.md`.
3. **Count the queries, not only their time.** Turn on the query log for one request. The same query once per row is fixed with a join or `where id = any($1)`, not with an index.
4. **Choose the index from the query.** Columns compared with `=` first, then the one used for a range or for sorting. A foreign key does not bring an index on its own column; add one when you join or delete through it.
5. **Page by key, not by `offset`.** `offset 100000` reads and throws away 100,000 rows:
   ```sql
   where (created_at, id) < ($1, $2) order by created_at desc, id desc limit 50
   ```
6. **Measure again** with the same values. If the plan did not change, take the index out. Every index makes writes slower.

Traps:

- `not in (select …)` returns no rows at all when the subquery holds one `null`. Use `not exists`.
- A function around a column (`lower(email)`, `created_at::date`) hides it from a plain index. Index the expression, or compare with a range.
- Use `timestamptz` for a moment in time. `timestamp` forgets the zone.
- `between` loses most of the last day. Write `>= start and < next_day`.
- Read then write in two statements lets two requests win at once. Use one `update … where … returning`, `on conflict`, or `for update`.

If the program connects through a pooler, read `references/connections.md` before you use `set`, a session lock or `listen`. If it gets fewer rows than you do, row security may filter them; owners and superusers pass it by (`access-control` skill).

On a live table, create an index with `create index concurrently`, outside a transaction. If it fails, it leaves an invalid index that has to be dropped. For other schema changes use the `database-migration` skill.

Done when you can show the plan before and after on realistic data, and the query returns the same rows.
