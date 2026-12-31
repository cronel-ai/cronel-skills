# Locks and files

Checked with the documentation of 3.55 (December 2026).

## "database is locked"

Read the extended error code. The text is the same for different causes.

| Code | What happened | What to do |
|---|---|---|
| `SQLITE_BUSY` | Another connection is writing | Set `busy_timeout`; shorten that transaction |
| `SQLITE_BUSY_SNAPSHOT` | This transaction has read, another connection wrote since, and now this one wants to write | Waiting cannot help. Roll back, run it all again, and begin with `begin immediate` |
| `SQLITE_LOCKED` | A conflict inside the same connection or a shared cache | Finish or close the open statement |

Look for what keeps a transaction open: a result that is read slowly, a network call between two statements, a `commit` that is missing on the error path, a database browser on the developer's screen.

Drivers differ. The default waiting time is 5 seconds in Python's `sqlite3` and 0 in Node's `node:sqlite`. Node's module switches foreign keys on, Python's does not. Ask with a pragma.

## Write-ahead logging

`pragma journal_mode = wal` is stored in the file; you set it once. Readers no longer block the writer, and the writer does not block readers. There is still only one writer.

- All processes have to be on the same machine. On a network drive, or a volume shared by two hosts, it does not work and can destroy the file. Then use a database server.
- A reader that never ends keeps the log from being cleaned, and the `-wal` file grows without limit.
- `pragma synchronous = normal` is safe against damage in this mode, but the last commits can be missing after a power cut.
- Versions 3.7.0 to 3.51.2 have a rare error that can damage a file when two connections write or clean the log at the same moment. It is fixed in 3.51.3, and in 3.50.7 and 3.44.6.

## Copying, moving, deleting

- Safe on a live database: `vacuum into 'copy.db'`, the driver's backup function, the tool `sqlite3_rsync`.
- Safe otherwise: close all connections, then copy the file. If a `-wal` or `-journal` file is still there, it belongs to the database and goes with it.
- Do not delete `-wal`, `-shm` or `-journal` to get rid of a lock. A journal left behind by a crash is what repairs the file.
- Never replace the file while a program has it open.

## Types

- Without `strict`, a type is a wish: `'abc'` goes into an `integer` column. `strict` tables exist from 3.37 and know `int`, `integer`, `real`, `text`, `blob` and `any`.
- There is no date type and no boolean type. Choose one form for times, for example UTC text like `2026-12-31T14:03:00Z`, or whole seconds, and keep to it. Two forms in one column sort wrongly.
- `integer primary key` is the row number itself and fills itself in. `int primary key` is not the same and does not.
- Numbers above 2^53 lose digits in JavaScript unless the driver returns them as BigInt.

## Queries that surprise

- `group by` with a column that is neither grouped nor aggregated is accepted, and gives a value from some row.
- `like` ignores upper and lower case for a to z only.
- After large changes, `pragma optimize` refreshes the statistics for the query planner.

## When it is the wrong choice

Many processes that write all the time, several servers, or a file on network storage: take a database server. For a site with one server and mostly reads it is a good choice.
