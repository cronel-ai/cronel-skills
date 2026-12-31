# Changing a SQLite table

Checked with the documentation of 3.55 (December 2026). The examples about lost rows were run on 3.51.1. Look at `select sqlite_version()` in the program itself: phones, language runtimes and the system's command line all carry different versions.

## What works without a rebuild

| Change | From version |
|---|---|
| Rename a table; add a column | always |
| Rename a column | 3.25 |
| Drop a column | 3.35. Not when it is a key, unique, indexed, or used in a check, trigger or view |
| Set or drop `not null`, add or drop a check | 3.53 |
| Anything else: type, unique, primary key, foreign key, order | rebuild |

A column added with `add column` cannot be unique or a primary key. With `not null` it needs a default. The default cannot be `current_timestamp` or an expression in parentheses.

## The rebuild, in order

1. Take a backup with `vacuum into`, and note the row counts of this table and all tables that refer to it.
2. `pragma foreign_keys = off;` with no transaction open. Ask `pragma foreign_keys;` and go on only if it says 0.
3. `begin immediate;`
4. Save the text of its indexes, triggers and views:
   `select type, sql from sqlite_schema where tbl_name = 'authors' and sql is not null;`
   Look for views that name the table as well, and drop them now. A view that points to a missing table makes the rename in step 8 fail.
5. `create table new_authors (…);`
6. `insert into new_authors (id, name) select id, name from authors;` Name the columns. `select *` depends on their order.
7. `drop table authors;`
8. `alter table new_authors rename to authors;`
9. Create the indexes, triggers and views again. The indexes and triggers went with the old table.
10. `pragma foreign_key_check;` must return no rows. Compare the counts from step 1.
11. `commit;` and then `pragma foreign_keys = on;`

**Keep this order.** If you rename the old table first and then create the new one, SQLite rewrites the child tables: `references authors` becomes `references "old_authors"`, a table you drop a moment later.

## What the wrong order does

With foreign keys still on, `drop table` first deletes every row. What follows depends on the child table:

| Rule in the child table | Result |
|---|---|
| `on delete cascade` | All child rows are gone, no error |
| `on delete set null` | All links are null, no error |
| none | "FOREIGN KEY constraint failed", nothing lost |

`foreign_key_check` is clean in the first two cases. Only the counts and the null links show it.

## Migration tools

Most tools run each migration in a transaction of their own. Then the pragma in your file is ignored. Look in the tool's documentation for one of these:

- its own way to rebuild a table, which handles the keys;
- a switch that runs this one migration without a transaction, so that you write `begin` and `commit` yourself;
- a place to set the pragma on the connection before the migrations start.

`pragma defer_foreign_keys = on` is no way out. It delays the check until the commit, but cascades still run.

Python's `sqlite3` opens a transaction by itself before `insert`, `update`, `delete` and `replace`. A pragma after one of them, without a `commit`, is ignored too. With `autocommit=False` (3.12) a transaction is always open, so `pragma foreign_keys = on` never takes effect either. For a migration, open the connection with `autocommit=True` or `isolation_level=None`.

## Filling a large table

Everything in one transaction is fast, but blocks all other writers until it ends. For a program in use, copy in portions into the new table while the old one still serves, and switch in a short last step.
