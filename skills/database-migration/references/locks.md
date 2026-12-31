# Which statement stops whom

Checked with PostgreSQL 19 and MySQL 9.7 (December 2026). Ask the server for its version (`select version()`) and look the statement up in the manual of that version.

## The queue

An `alter table` needs the table for itself, if only for a moment. While it waits for a running query, all later queries on that table wait behind it. A change of one millisecond then stops the site for as long as the oldest open transaction lives.

```sql
-- PostgreSQL, for this session only
set lock_timeout = '3s';
alter table orders add column note text;
```

If it times out, wait and try again. In MySQL set `lock_wait_timeout` for the session; the default is a year. Look for old open transactions first.

## PostgreSQL

| Change | On a large table | Better |
|---|---|---|
| Add a column, also with a constant or `now()` as default | Quick | |
| Add a column with `gen_random_uuid()`, `clock_timestamp()`, identity or `generated … stored` | Rewrites the table, stops reads and writes | Add it empty, fill in batches, then set the default |
| Change a type | Mostly a rewrite; `varchar` to `text` is not | A new column |
| `set not null` | Reads the whole table under the full lock | `add constraint c not null col not valid`, then `validate constraint c`. Before 18: a `check (col is not null) not valid`, validate it, then `set not null` |
| Foreign key or check | Reads the whole table | `not valid` first, `validate constraint` in a later transaction. Reads and writes go on during validation |
| Index | Stops writes | `create index concurrently`, not in a transaction |
| Unique constraint | Stops reads and writes | Build the unique index concurrently, then `add constraint … unique using index` |
| Drop a column | Quick; the space comes back later | |

After `create index concurrently` fails, an invalid index is left. `if not exists` then finds it and reports success. Check:

```sql
select indexrelid::regclass from pg_index where not indisvalid;
```

It waits for all older transactions, and it does not work on a partitioned table as a whole: build it on each partition.

## MySQL

Say what you accept, and the server refuses instead of locking:

```sql
alter table orders add column note text, algorithm=instant;
alter table orders add index (customer_id), algorithm=inplace, lock=none;
```

| Change | |
|---|---|
| Add or drop a column | Instant, up to 255 times per table; then the table has to be rebuilt |
| Index | Writes go on |
| Change a type, drop the primary key, convert the character set | Copies the table, writes stop |
| Make a `varchar` longer | In place, but not across the limit of 255 bytes |

Each statement commits at once. A migration of three statements that fails in the second leaves the first one in place, so put one change into one migration. A long change also delays the replicas.

## Filling old rows

- In batches by primary key, one short transaction each, with a pause. Not `offset`.
- Only rows that still need it (`where new_col is null`), so that it can stop and go on.
- New rows must be right already: the program or a trigger writes both columns before you start.
- Outside the migration, as a job. A deploy should not wait for hours.
- At the end, count the rows that are still empty or differ.

## The migration tool

Most tools wrap a migration in a transaction. For `concurrently` switch that off, in this migration alone:

| Tool | Switch |
|---|---|
| Django | `atomic = False` and `AddIndexConcurrently` |
| Rails | `disable_ddl_transaction!` in the class and `algorithm: :concurrently` |
| Laravel | `public $withinTransaction = false;` and `->online()` on the index |
| Alembic | `with op.get_context().autocommit_block():` |

Read the SQL the tool produces before you trust it: `sqlmigrate` in Django, `upgrade --sql` in Alembic. A tool that compares models with the database turns a rename into "drop and add", and the data is gone. In Laravel, `->change()` drops every property of the column that you do not repeat, such as a default.
