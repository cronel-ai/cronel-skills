---
name: concurrency-check
description: Finds races such as check-then-act, lost updates and double submits, fixes them in the right place and provokes them in a test. Use it when two requests, tabs, workers or taps can hit the same data, when you add a lock, or when a bug shows up only sometimes.
license: MIT
metadata:
  version: "1.0"
---

# Concurrency check

Every `await`, every query and every released lock is a gap in which the world can change. Look for a decision made before the gap and used after it.

1. **List what the change shares:** rows, files, maps, screen state, another service. For each one, name everybody who can write it: a second request, a second tab, a worker, a second server, a scheduled job, the same function called again.
2. **Look for these shapes:**

   | Shape | Fix |
   |---|---|
   | Check, then act: `if (!exists) create()` | Let the store decide: a unique constraint, `insert … on conflict`, `open(path, "x")` |
   | Read, change, write back | `set stock = stock - 1 where id = $1 and stock > 0`, then look at the number of rows; or a version column |
   | Read before the lock, used inside it | Read again inside the lock |
   | Limit or permission checked, then a slow call, then the write | Check again in the same step as the write |
   | A late answer overwrites a newer one | Number the requests and drop old answers; abort the earlier request |
   | Two callers fill the same cache entry | Store the promise, not the value, and remove it on failure |
   | Double submit | A key made by the client plus a unique constraint. A disabled button is not enough |
   | Undo restores an old copy | Undo only if nothing changed since |

3. **"Single-threaded" does not protect you.** JavaScript, `asyncio` and Swift actors all let other work in at each `await`.
4. **Check each lock:**
   - it covers the read as well as the write;
   - several locks are taken in the same order everywhere;
   - no network call and no callback happens while it is held;
   - a lock in memory protects one process, so ask how many run;
   - a lock with an expiry can run out while its holder still works. The store has to refuse the older holder (a rising number stored with the data), and you release only your own lock. In Redis that is `DELEX key IFEQ token` from 8.4, a small script before.
5. **Cancel at each gap.** If the user leaves or a time-out hits here, what is half done, and who finishes or undoes it?
6. **Provoke it.** Make both callers meet inside the gap instead of hoping with `sleep` or a loop. Code for JavaScript, Go and SQL: `references/provoke-in-a-test.md`. Take the fix out once and see the test fail.

A lock is the last choice. A constraint or one atomic statement works across servers and cannot be forgotten.

Done when you can name, for each shared thing, what stops two writers, and the test fails without it.
