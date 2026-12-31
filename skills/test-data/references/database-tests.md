# A clean database for every test

Look at what the project does and keep to it. If there is nothing, choose by what the tests need:

| Way | Good for | What it breaks |
|---|---|---|
| Roll back a transaction after each test | Fast tests of one connection | Code that opens its own connection does not see the rows. Code that commits, or that tests a commit hook or a lock, cannot be tested |
| Empty the tables before each test | Code with several connections | Parallel tests on the same database delete each other's rows |
| One database per parallel worker | Parallel runs | A little setup; combine it with one of the two above |
| Unique values, nothing deleted | Tests through a running server | Checks on totals; the database grows |

Clean **before** a test, not after. After a crash there is no "after", and the rows of a failed test help you to understand it.

## Traps in PostgreSQL

- **Ids go on counting.** A rollback does not give sequence values back. Do not write `expect(order.id).toBe(1)`.
- **Time stands still inside a transaction.** `now()` and `current_timestamp` give the start of the transaction. In a test that runs in one transaction, all rows get the same `created_at`, and "newest first" is in no fixed order. Set the times yourself. `clock_timestamp()` moves on.
- **An error ends the transaction.** After a constraint violation, all later queries fail until a rollback. Put the statement that should fail inside a savepoint.
- **A quick copy per worker:**
  ```sql
  create database app_test_3 template app_test;
  ```
  Nobody may be connected to `app_test` while this runs. Run the migrations once on the template, then copy it.

## Be sure it is the test database

Before anything empties a table, check the name of the database in code, and stop if it does not end in `_test` or in the worker's number. A wrong variable in the shell is enough to empty the wrong one.

```ts
const { rows } = await db.query('select current_database() as name');
if (!/_test(_\d+)?$/.test(rows[0].name)) throw new Error(`refusing to clean ${rows[0].name}`);
```

## Seeds

Keep the seed for people who try the product by hand apart from the data of the tests. Tests that count on seeded rows fail when somebody improves the demo.

Lists that are part of the product, such as countries, roles and plans, belong in a migration. Tests may rely on them.

## A different engine for tests

SQLite in place of PostgreSQL or MySQL has other types, other locks, and other rules for `null` and sorting. Tests of queries, constraints and transactions need the engine and the main version you run in production.
