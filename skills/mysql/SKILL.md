---
name: mysql
description: Writes MySQL and MariaDB queries, transactions and tables that behave as intended, where habits from other databases give silent errors. Use it when a project runs on MySQL or MariaDB and you write SQL, see a deadlock or "lock wait timeout", get duplicate or missing rows, or a query ignores its index.
license: MIT
metadata:
  version: "1.0"
---

# MySQL

Much SQL written for another database also runs here and means something else. The dangerous cases give a warning nobody reads, or nothing at all.

1. **Look first.** MySQL and MariaDB have gone separate ways, so ask which one it is:
   ```sql
   select version(), @@sql_mode, @@transaction_isolation, @@time_zone;
   show create table orders;
   ```
   Then `show warnings` after each statement you try by hand.
2. **Read the plan** with `explain`. `explain analyze` runs the statement; use it on a `select` only.
3. **Compare like with like.** A text column compared with a number does not use its index, and `'12abc' = 12` is true:
   ```sql
   where phone = 4915112345     -- reads every row
   where phone = '4915112345'   -- uses the index
   ```
   The same happens when the program binds the parameter as a number.
4. **Every `update` and `delete` needs an index for its `where`.** InnoDB locks each row it reads, not each row it changes. Without an index that is the whole table, and the gaps between rows too, so inserts wait.
5. **Know what is rolled back.** After a deadlock (1213) the whole transaction is gone. After a lock wait timeout (1205) only the last statement is, and the earlier ones are still open. Roll back yourself in both cases, and run the whole transaction again.
   Before you change isolation, locking reads or retries, read `references/locks.md`.
6. **Do not use `insert ignore` to skip duplicates.** It also turns other errors into warnings and bends wrong values until they fit. Write `on duplicate key update id = id`. With more than one unique key, check which one matched: only one row is updated.
7. **Treat text on purpose.** Write `utf8mb4`; the name `utf8` normally means three bytes and refuses emoji. The default order treats `a`, `A` and `ä` as equal, in unique keys too. For codes and tokens use a `_bin` or `_as_cs` collation.
8. **A schema change commits at once.** `create`, `alter` and `drop` end the open transaction, so `rollback` brings nothing back. Use the `database-migration` skill.

Coming from PostgreSQL, or on MariaDB, read `references/differences.md` before you write.

Done when the plan uses the index you meant, `show warnings` is empty, and the change was tried with two connections at once.
