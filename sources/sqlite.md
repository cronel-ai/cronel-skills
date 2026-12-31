| Claim | Source | Version | Checked |
|---|---|---|---|
| The foreign key pragma does nothing inside a transaction; the default is off | https://www.sqlite.org/pragma.html#pragma_foreign_keys | 3.55 | 2026-12-31 |
| `drop table` deletes all rows first and starts the foreign key actions | https://www.sqlite.org/foreignkeys.html | 3.55 | 2026-12-31 |
| What `alter table` can do and from which version; the order of a rebuild; renaming the old table first rewrites references | https://www.sqlite.org/lang_altertable.html, https://www.sqlite.org/changes.html | 3.55 | 2026-12-31 |
| A write after a read fails when another connection wrote in between | https://www.sqlite.org/lang_transaction.html, https://www.sqlite.org/rescode.html | 3.55 | 2026-12-31 |
| Write-ahead logging: one writer, one machine, stored in the file, a reader stops the cleaning, the rare error and its fix | https://www.sqlite.org/wal.html | 3.55 | 2026-12-31 |
| `synchronous = normal` in that mode: no damage, last commits can be lost | https://www.sqlite.org/pragma.html#pragma_synchronous | 3.55 | 2026-12-31 |
| Copying a live file; journals belong to the file; safe ways to copy | https://www.sqlite.org/howtocorrupt.html, https://www.sqlite.org/lang_vacuum.html | 3.55 | 2026-12-31 |
| Loose types, null in primary keys, double-quoted text, no date or boolean type, loose `group by` | https://www.sqlite.org/quirks.html, https://www.sqlite.org/stricttables.html | 3.55 | 2026-12-31 |
| `like` ignores case for a to z only | https://www.sqlite.org/lang_expr.html | 3.55 | 2026-12-31 |
| When SQLite is the wrong choice | https://www.sqlite.org/whentouse.html | 3.55 | 2026-12-31 |
| Python: own transactions, `autocommit`, waiting time of 5 s | https://docs.python.org/3/library/sqlite3.html | 3.15 | 2026-12-31 |
| Node: foreign keys on by default, waiting time 0, BigInt | https://nodejs.org/api/sqlite.html | current | 2026-12-31 |

Run on 2026-12-31 on throwaway files with SQLite 3.51.1 through Python 3.14:

- Pragma inside the transaction, then the rebuild: the pragma stayed at 1, all 3 child rows were gone, `foreign_key_check` returned nothing. With the pragma before `begin`: 3 of 3 rows left.
- `on delete set null`: all links null, no error. Without a rule: "FOREIGN KEY constraint failed".
- `defer_foreign_keys = on` inside the transaction: the child rows were gone too.
- Old table renamed first: the child table then referred to `"old_authors"`.
- A view on the table: the rename failed with "no such table".
- Read, then write after another connection wrote: `SQLITE_BUSY_SNAPSHOT` after 0.00 s with a waiting time of 3 s.
- Four connections, 100 transactions each with `begin immediate` and a waiting time of 10 s: no error, all 400 rows there.
- Python with `autocommit=False`: `pragma foreign_keys = on` left the value at 0.
