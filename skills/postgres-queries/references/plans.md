# Reading a plan

Read from the most indented line outwards. Each line shows an estimate, then what happened:

```
Nested Loop  (cost=0.42..8123.10 rows=12 width=64) (actual time=0.05..412.33 rows=48210 loops=1)
  ->  Seq Scan on orders  (… rows=12 …) (actual … rows=48210 loops=1)
        Filter: (status = 'open')
        Rows Removed by Filter: 951790
  ->  Index Scan using customers_pkey on customers  (…) (actual time=0.008..0.008 rows=1 loops=48210)
```

`actual time` and `rows` are per loop. Multiply by `loops`: the last line costs 48,210 × 0.008 ms.

| What you see | What it means | What to try |
|---|---|---|
| Estimated rows far from actual rows | The planner chose blindly; everything above this line is suspect | `analyze table_name`; `create statistics` when two columns depend on each other |
| `Seq Scan` with many `Rows Removed by Filter` | It read the table to find a few rows | An index on the filtered column |
| `Seq Scan` that keeps most of its rows | Reading the table is the right choice | Leave it, or ask for less data |
| `Nested Loop` with a very high `loops` | One lookup per row | Fix the estimate; an index on the inner side |
| `Sort Method: external merge  Disk:` | The sort did not fit in memory | An index in the wanted order; fewer or narrower rows; `work_mem` for this query |
| `Heap Fetches` high in an `Index Only Scan` | It went to the table anyway | `vacuum table_name` |
| `Index Cond` lacks a column that is in `Filter` | The index does not cover that condition | Another column order. From 18 on, an index on `(a, b)` can serve `where b = 5` too, if `a` has few different values; many `Index Searches` show that it does not pay |

Notes:

- From version 18 on, `analyze` shows `buffers` by itself, rows per loop with decimals, and `Index Searches`. In 19 compiling at run time (`jit`) is off by default.
- `buffers` counts pages of 8 kB. `read` came from outside PostgreSQL's cache, `hit` from it. Run the query twice and compare the second runs.
- A prepared statement may switch to a plan that ignores the values. When the program is slow and `psql` is fast, test with `prepare` and `execute`, or set `plan_cache_mode = force_custom_plan` for the session.
- On a small table PostgreSQL picks a `Seq Scan` even when a good index exists. That is not a fault of the index.
- For a list of the slowest statements on a server, `pg_stat_statements` has to be enabled. Sort by `total_exec_time`, not by the slowest single run.

## When the query waits instead of working

A short plan and a long time usually mean a lock:

```sql
select pid, state, wait_event_type, now() - xact_start as open_for, left(query, 80)
from pg_stat_activity
where wait_event_type = 'Lock' or state = 'idle in transaction';
```

`pg_blocking_pids(pid)` names who holds it. Do not end another session without asking.
