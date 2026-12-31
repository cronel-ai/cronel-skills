---
name: database-migration
description: Changes a database schema without losing data or stopping the running version. Use it when a task adds, changes or removes a table, a column or an index.
license: MIT
metadata:
  version: "1.1"
---

# Database migration

The old version of the program and the new schema run together for a while. Every step must work for both.

1. **Read first.** Find how the project names and runs its migrations. Never change one that has already run anywhere.
2. **Add, move, then remove.** Add the new column or table without a requirement old rows break. Write to both. Fill the old rows in small batches. Read from the new one. Remove the old one in a later release. A rename is the same: add and remove, never one step.
3. **Watch the locks.** Say for each statement whether it holds up reads or writes on a large table. Build an index in the way the database offers without a lock. Even a quick `alter table` blocks everyone while it waits behind one long query, so give it a short lock timeout and try again. Before you write a statement for a table in use, read `references/locks.md`. On SQLite, read the `sqlite` skill first: rebuilding a table can delete rows in others.
4. **Say how to go back.** Write the way back, or say that there is none and what a backup must cover.
5. **Test with rows.** Run it on a copy of the old schema that has rows in it: none, normal ones, and the worst you can think of, such as empty and repeated values. Compare the counts before and after.

Never run a migration against a shared or production database yourself. That needs a person's approval.

Done when the old version of the program still works on the new schema, the way back was tried, and the counts match.
