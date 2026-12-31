---
name: background-jobs
description: Builds queue workers and scheduled jobs that survive a second delivery, a crash halfway, a message that always fails and a run that never started. Use it when you move work out of a request, add a cron or nightly task, or when a job ran twice, got stuck or did not run.
license: MIT
metadata:
  version: "1.0"
---

# Background jobs

A queue promises that a job runs at least once, not exactly once. A schedule promises even less. Write the job so that both are fine.

1. **Use the queue the project has.** If there is none and the volume is small, a table in the same database read with `for update skip locked` is often enough.
2. **Enqueue after the commit.** Inside the transaction, the worker may start before the row is visible, or work on a change that was rolled back.
   ```python
   # wrong
   order.save(); send_receipt.delay(order.id)
   # right (Django)
   order.save(); transaction.on_commit(lambda: send_receipt.delay(order.id))
   ```
   When losing the job is not acceptable, write it as a row in the same transaction and let a worker pick it up.
3. **Send ids, not objects.** Load the current state in the job and ask if the work is still wanted. During a deploy new workers read old messages, so the old format has to work for a while.
4. **Expect two runs, also at the same time.** Put the effect and the "done" mark in one transaction. Give calls to other systems an idempotency key made from the job's id. Save progress in long jobs.
5. **Put the time limits in order:** outgoing call < whole job < visibility time-out of the queue. If the job outlives the time-out, a second worker starts it while the first is still busy. Defaults surprise people: `references/queues-and-schedules.md`. On `SIGTERM`, stop taking jobs, finish or give back the current one.
6. **Sort the failures.** Temporary: a few more tries with growing, random waits. Permanent (bad data, deleted record): straight to the dead-letter queue. Alert on the first message there, and have a tested way to send it back.
7. **For a schedule decide four things:** time zone, what happens when the last run is still going, what happens to runs missed while the system was down, and one runner although several servers are up. Take the period from the last successful run, not from "yesterday".
8. **Notice what did not happen.** A job that never starts logs no error. Save start, end and number of items for each run. Alert when the last success is older than the interval plus some slack, from outside the scheduler. For queues, alert on the age of the oldest message; length says little.

Test: kill the worker halfway and run again; run the same job twice at once; send a message that cannot be read; stop the scheduler and wait for the alert.

Done when the result is the same after each of the first two, the third ends in the dead-letter queue, and the alert came.
