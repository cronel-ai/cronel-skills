# Locks and transactions in InnoDB

Checked with the manual of MySQL 9.7 (long-term release, December 2026). For another version, open the same page of its manual. 8.0 has had no updates since April 2026.

## What is locked

The default isolation is `repeatable read`. At that level a locking statement (`update`, `delete`, `select … for update`) locks every index entry it passes, and the gap before it.

- With a unique key and all its columns compared with `=`: one row.
- With a range or a plain index: the entries in the range and their gaps. Nobody can insert there.
- With no usable index: everything.

At `read committed` there are nearly no gap locks, and rows that do not match are released again. Then new rows can appear between two reads. Change the level only when you know that nothing in the transaction depends on it.

## A read and a write see different things

In `repeatable read`, a plain `select` shows the state from the first read of the transaction. `update` and `select … for update` work on the newest state. So this can oversell:

```sql
start transaction;
select stock from items where id = 7;             -- 1, from the snapshot
-- another transaction sells the last one and commits
update items set stock = stock - 1 where id = 7;  -- now -1
```

Better, in one statement, and look at the number of changed rows:

```sql
update items set stock = stock - 1 where id = 7 and stock > 0;
```

Or read with `for update` from the start. Do not mix plain reads and locking statements in one transaction.

MariaDB does this differently from 11.6.2 on (`innodb_snapshot_isolation`): the `update` fails with error 1020, and the whole transaction is rolled back. The program has to retry on 1020 as well.

## Two errors, two results

| Error | What was undone | What you do |
|---|---|---|
| 1213 deadlock | The whole transaction | Run it all again |
| 1205 lock wait timeout, 50 s by default | Only the last statement; locks and earlier changes stay | `rollback`, then run it all again |

`innodb_rollback_on_timeout` makes 1205 undo everything. It is off by default and needs a restart.

A retry in the program covers the whole transaction, from its first read, a few times with a growing random pause. A framework that retries only the last statement continues inside a transaction that is no longer there.

## Fewer deadlocks

- Touch tables and rows in the same order everywhere. Sort the ids before a loop.
- Keep transactions short: no call to another service between the first change and the commit.
- Add the missing index. Many deadlocks are two scans that meet.
- Look at the last one with `show engine innodb status`.

## Who is waiting for whom

```sql
select * from sys.innodb_lock_waits\G
select * from performance_schema.metadata_locks where lock_status = 'PENDING';
```

A connection that sits idle inside a transaction holds its locks. Ask before you end another connection.

## Queues

`select … for update skip locked limit 10` lets several workers take different rows. Index the columns in `where` and `order by`, or each worker locks more than it takes.

## Changing many rows

A `delete` or `update` over millions of rows holds millions of locks and delays the replicas. Go in portions by primary key, commit each, and wait when the replicas fall behind.
