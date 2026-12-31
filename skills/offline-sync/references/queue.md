# The queue

Use the project's database. If it already has a sync library, learn its queue first instead of building a second one.

## Table

```sql
CREATE TABLE outbox (
  op_id       TEXT PRIMARY KEY,           -- UUID made on the device
  seq         INTEGER NOT NULL UNIQUE,    -- order of creation
  account_id  TEXT NOT NULL,
  record_id   TEXT NOT NULL,
  kind        TEXT NOT NULL,              -- 'note.update'
  version     INTEGER NOT NULL,           -- shape of the payload
  payload     TEXT NOT NULL,
  base_rev    TEXT,                       -- server revision the edit started from
  attempts    INTEGER NOT NULL DEFAULT 0,
  next_try_at INTEGER NOT NULL DEFAULT 0,
  state       TEXT NOT NULL DEFAULT 'waiting'   -- waiting, sending, refused
);
```

`base_rev` tells the server what the person had seen. Without it, a conflict cannot be noticed.

## Write

```ts
await db.withExclusiveTransactionAsync(async (txn) => {
  await txn.runAsync('UPDATE notes SET body = ?, pending = 1 WHERE id = ?', [body, id]);
  await txn.runAsync(
    `INSERT INTO outbox (op_id, seq, account_id, record_id, kind, version, payload, base_rev)
     VALUES (?, (SELECT COALESCE(MAX(seq), 0) + 1 FROM outbox), ?, ?, 'note.update', 1, ?, ?)`,
    [opId, accountId, id, JSON.stringify({ body }), baseRev],
  );
});
```

This example uses `expo-sqlite`. There, `withTransactionAsync` also takes in other queries that happen to run at the same moment. The exclusive form does not. But it opens its own connection, where `PRAGMA foreign_keys = ON` from your set-up does not count, and inside a transaction that setting has no effect. If you rely on foreign keys, use `withTransactionAsync` and keep other queries away while it runs.

## Send

1. Take the oldest entry of each record that is `waiting` and due. Skip a record that has a `refused` entry.
2. Mark it `sending`, send it with `op_id` as the idempotency key and a time limit.
3. Success: in one transaction, store the server's answer and delete the entry.
4. May work later: back to `waiting`, `attempts + 1`, next try after `min(5 min, 2^attempts s)` times a random factor between 0.5 and 1.
5. Will never work: `refused`, with the reason for the person.

- **At start, set every `sending` back to `waiting`.** The app was closed in the middle. Repeating is safe because of `op_id`.
- **One sender.** The start, the return to the foreground, the network event and the background task can all fire at once. Share one running promise in the process. Where two processes can run (widget, extension, second browser tab), use a lock.
- When the connection is back, do not let every device send in the same second. The random factor does that.

## Merging entries

Ten edits of one text need not be ten requests. Join them only while they are `waiting`, never when one is `sending`: the server may have it already. Create and then delete, both unsent: remove both.

## Files

Store the file in a folder of the app that the system does not empty, not in the cache. Upload the file first, then send the operation that refers to it. Use an upload that can continue after a break. Delete the local copy after the server confirms.

## Triggers

- App start and return to the foreground: always.
- Network is back: a hint to try now. In NetInfo, `isInternetReachable` can be `null`, which means unknown, not offline.
- Background: `expo-background-task` and WorkManager run periodic work no more often than every 15 minutes, and only when the system allows it. On iOS nothing runs after the person has closed the app by swiping.

## With TanStack Query

Its paused mutations can serve as a small queue. Three things are easy to miss:

- After a restart only the data of a mutation is there, not its function. Set `setMutationDefaults` for the key before you call `resumePausedMutations`.
- Stored state older than `maxAge` is thrown away, with unsent writes in it. The default is 24 hours.
- Mutations run in parallel. Give those of one record the same `scope: { id }`.

For work that people cannot afford to lose, use your own table.
