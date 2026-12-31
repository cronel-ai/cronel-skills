| Claim | Source | Version | Checked |
|---|---|---|---|
| Which changes rewrite or read the table; `not valid` and `validate`; unique by index; dropped columns | https://www.postgresql.org/docs/current/sql-altertable.html | 19 | 2026-12-31 |
| `not null … not valid` came with 18 | https://www.postgresql.org/docs/release/18.0/ | 18 | 2026-12-31 |
| Later requests wait behind a waiting one | https://github.com/postgres/postgres/blob/master/src/backend/storage/lmgr/README | master | 2026-12-31 |
| `lock_timeout` | https://www.postgresql.org/docs/current/runtime-config-client.html | 19 | 2026-12-31 |
| `create index concurrently`: no transaction, waits, invalid rest, `if not exists`, partitions | https://www.postgresql.org/docs/current/sql-createindex.html | 19 | 2026-12-31 |
| MySQL: instant, in place and copying changes, 255 times, `varchar` limit | https://dev.mysql.com/doc/refman/9.7/en/innodb-online-ddl-operations.html | 9.7 | 2026-12-31 |
| MySQL: `algorithm` and `lock` refuse instead of locking; replicas | https://dev.mysql.com/doc/refman/9.7/en/innodb-online-ddl-limitations.html, https://dev.mysql.com/doc/refman/9.7/en/alter-table.html | 9.7 | 2026-12-31 |
| MySQL: `lock_wait_timeout` of a year | https://dev.mysql.com/doc/refman/9.7/en/server-system-variables.html | 9.7 | 2026-12-31 |
| MySQL: each schema change commits | https://dev.mysql.com/doc/refman/9.7/en/implicit-commit.html | 9.7 | 2026-12-31 |
| Django, Rails, Alembic: running without a transaction | https://docs.djangoproject.com/en/6.0/ref/contrib/postgres/operations/, https://api.rubyonrails.org/classes/ActiveRecord/Migration.html, https://alembic.sqlalchemy.org/en/latest/api/runtime.html | current | 2026-12-31 |
| Laravel: `$withinTransaction`, `online()`; `->change()` drops what is not repeated | https://laravel.com/docs/13.x/migrations, https://laravel.com/docs/11.x/upgrade | 13, 11 | 2026-12-31 |

The steps in SKILL.md are a way of working. The SQL was not run: no PostgreSQL or MySQL server was at hand. The loss of rows on SQLite was run; see `sources/sqlite.md`.
