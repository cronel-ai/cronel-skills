# Connections, poolers and what depends on the session

Checked with PostgreSQL 19 and the documentation of PgBouncer (December 2026).

## Behind a pooler

With `pool_mode = transaction`, each transaction can land on another server connection. Many hosted databases give you such an address, often on another port. What belongs to a session then gets lost, or stays behind for the next user:

| Does not work | Instead |
|---|---|
| `set timezone = …`, `set search_path = …` | `set local …` inside the transaction, or a setting on the role |
| `pg_advisory_lock()` | `pg_advisory_xact_lock()` |
| `listen` | A direct connection |
| `prepare` in SQL | The driver's prepared statements, if the pooler allows them (`max_prepared_statements` above 0) |
| Temporary tables across transactions | Create with `on commit drop` and use in the same transaction |
| A result held open with `with hold` | Page by key |

Some errors point to it: "prepared statement does not exist", or a setting that is right sometimes and wrong at other times.

Migrations, `create index concurrently` and dumps go through the direct address.

A `set` with a customer's id is dangerous here: the next request may read with it. Use `set local`, in the same transaction as the query.

## How many connections

- Each connection is a process with memory of its own. More connections than the machine can work on make everything slower.
- Count them all: processes × pool size, for the web, the workers, the jobs and the previews. The sum has to stay below `max_connections`, with some left for a person.
- Serverless functions each open their own. Put a pooler in front.
- A pool that is empty is often a leak: a connection not given back on the error path, or a transaction held open during a request to another service.

## Limits worth setting

On the role of the program, not in the configuration file, so that maintenance is not cut off:

```sql
alter role app set statement_timeout = '30s';
alter role app set idle_in_transaction_session_timeout = '60s';
alter role app set lock_timeout = '5s';
```

A pooler can refuse or ignore settings that come with the connection. Ask `show statement_timeout;` over the same path the program takes.

## Keys

`uuidv7()` is built in from version 18. Its values rise with time, so new rows land at the end of the index. The time can be read from the value; use random ones where that gives something away.
