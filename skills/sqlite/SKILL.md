---
name: sqlite
description: Changes and uses SQLite databases without silent data loss, with safe table rebuilds, foreign keys that are really on, writers that do not collide and backups that open. Use it when an app, a script, a test or a small server keeps data in a SQLite file, or when you see "database is locked".
license: MIT
metadata:
  version: "1.0"
---

# SQLite

SQLite rarely complains. It takes text in a number column, leaves foreign keys unchecked and can delete rows you never named.

1. **Look first,** through the program's own driver. Each one brings its own version and defaults:
   ```sql
   select sqlite_version(); pragma foreign_keys; pragma journal_mode; pragma busy_timeout;
   ```
2. **Before you rebuild a table, switch foreign keys off outside the transaction.** A new type, a unique rule or another foreign key needs a rebuild. Inside a transaction the pragma does nothing. `drop table` then deletes the rows first, and `on delete cascade` takes every child row with it.
   ```sql
   -- wrong: afterwards books is empty
   begin;
   pragma foreign_keys = off;      -- ignored here
   -- create new_authors, copy the rows
   drop table authors;             -- deletes all books too
   alter table new_authors rename to authors;
   commit;

   -- right
   pragma foreign_keys = off;
   begin immediate;
   -- create new_authors, copy the rows, drop authors, rename new_authors
   pragma foreign_key_check;       -- must return no rows
   commit;
   pragma foreign_keys = on;
   ```
   No error appears, and `foreign_key_check` is clean, because the children are gone. Count the child rows before and after. Many migration tools open the transaction for you: read `references/change-a-table.md` before you write the migration.
3. **Switch foreign keys on for every connection.** They are off by default, and the file does not store the setting. Some drivers do it for you. Ask again after setting it.
4. **Start a transaction that will write with `begin immediate`.** After a plain `begin` and a `select`, the first write fails at once if another connection wrote in between; `busy_timeout` does not help. Run the whole transaction again.
5. **One writer at a time.** Use `pragma journal_mode = wal` for readers beside a writer, a `busy_timeout` of some seconds, and short transactions. If you see "database is locked", or several processes or a shared drive are involved, read `references/locks-and-files.md`.
6. **Let it check types.** Create new tables as `strict`. A primary key other than `integer primary key` allows null unless you write `not null`.
7. **Text goes in single quotes.** A misspelled column in double quotes can count as text.
8. **Never copy a live file.** Use `vacuum into 'backup.db'` or the driver's backup function. Open the copy and count rows. Leave `-wal` files alone; they hold data.

Try a schema change on a copy with child rows first, not on the person's only file.

Done when the row counts of all tables match, `pragma integrity_check` says ok, and two connections that write at once both succeed.
