| Claim | Source | Version | Checked |
|---|---|---|---|
| A text column compared with a number does not use its index | https://dev.mysql.com/doc/refman/9.7/en/type-conversion.html | 9.7 | 2026-12-31 |
| `explain analyze` runs the statement | https://dev.mysql.com/doc/refman/9.7/en/explain.html | 9.7 | 2026-12-31 |
| Which rows and gaps are locked, and every row without an index | https://dev.mysql.com/doc/refman/9.7/en/innodb-locks-set.html | 9.7 | 2026-12-31 |
| Isolation levels; do not mix plain and locking reads | https://dev.mysql.com/doc/refman/9.7/en/innodb-transaction-isolation-levels.html | 9.7 | 2026-12-31 |
| A snapshot holds for reads, not for changes | https://dev.mysql.com/doc/refman/9.7/en/innodb-consistent-read.html | 9.7 | 2026-12-31 |
| Deadlock undoes the transaction, a timeout only the statement; 50 s | https://dev.mysql.com/doc/refman/9.7/en/innodb-error-handling.html, https://dev.mysql.com/doc/refman/9.7/en/innodb-parameters.html | 9.7 | 2026-12-31 |
| Fewer deadlocks: same order, short, good indexes | https://dev.mysql.com/doc/refman/9.7/en/innodb-deadlocks-handling.html | 9.7 | 2026-12-31 |
| `skip locked` | https://dev.mysql.com/doc/refman/9.7/en/select.html | 9.7 | 2026-12-31 |
| Views that show who waits | https://dev.mysql.com/doc/refman/9.7/en/sys-innodb-lock-waits.html, https://dev.mysql.com/doc/refman/9.7/en/performance-schema-metadata-locks-table.html | 9.7 | 2026-12-31 |
| `insert ignore` turns errors into warnings and changes values | https://dev.mysql.com/doc/refman/9.7/en/insert.html, https://dev.mysql.com/doc/refman/9.7/en/sql-mode.html | 9.7 | 2026-12-31 |
| `on duplicate key update` with several unique keys updates one row | https://dev.mysql.com/doc/refman/9.7/en/insert-on-duplicate.html | 9.7 | 2026-12-31 |
| `utf8` is an old name; the default collation; spaces at the end | https://dev.mysql.com/doc/refman/9.7/en/charset-unicode-utf8.html, https://dev.mysql.com/doc/refman/9.7/en/charset-unicode-sets.html | 9.7 | 2026-12-31 |
| Schema changes commit at once | https://dev.mysql.com/doc/refman/9.7/en/implicit-commit.html, https://dev.mysql.com/doc/refman/9.7/en/atomic-ddl.html | 9.7 | 2026-12-31 |
| Modes: strict, `only_full_group_by`, `ansi_quotes`, `pipes_as_concat` | https://dev.mysql.com/doc/refman/9.7/en/sql-mode.html | 9.7 | 2026-12-31 |
| `concat()` with null; `last_insert_id()` gives the first id | https://dev.mysql.com/doc/refman/9.7/en/string-functions.html, https://dev.mysql.com/doc/refman/9.7/en/information-functions.html | 9.7 | 2026-12-31 |
| No partial index in `create index`; index on an expression | https://dev.mysql.com/doc/refman/9.7/en/create-index.html | 9.7 | 2026-12-31 |
| `timestamp` ends in 2038 and is converted; rounding of fractions | https://dev.mysql.com/doc/refman/9.7/en/datetime.html, https://dev.mysql.com/doc/refman/9.7/en/fractional-seconds.html | 9.7 | 2026-12-31 |
| `uuid()` is version 1 and not for secrets; `binary(16)` | https://dev.mysql.com/doc/refman/9.7/en/miscellaneous-functions.html | 9.7 | 2026-12-31 |
| Each other index carries the primary key | https://dev.mysql.com/doc/refman/9.7/en/innodb-index-types.html | 9.7 | 2026-12-31 |
| `boolean` is a small number; `enum` sorts by position; indexes for foreign keys | https://dev.mysql.com/doc/refman/9.7/en/numeric-type-syntax.html, https://dev.mysql.com/doc/refman/9.7/en/enum.html, https://dev.mysql.com/doc/refman/9.7/en/create-table-foreign-keys.html | 9.7 | 2026-12-31 |
| MariaDB: `returning`, `sequence`, `uuid`, `json` as text, sign-in, GTID | https://mariadb.com/docs/server/editions-and-compatibility/comparisons-with-other-databases/incompatibilities-and-feature-differences-between-mariadb-rolling-and-mysql | rolling | 2026-12-31 |
| MariaDB: `->` and `->>` from 13.1 | https://mariadb.com/docs/release-notes/community-server/about/compatibility-and-differences/mariadb-vs-mysql-compatibility | 13.1 | 2026-12-31 |
| MariaDB: error 1020 and the rollback from 11.6.2 | https://mariadb.com/docs/server/reference/sql-statements/administrative-sql-statements/set-commands/set-transaction | 11.6.2 | 2026-12-31 |

Read, not run: no MySQL or MariaDB server was at hand.
