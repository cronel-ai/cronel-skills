# Queues of the frameworks

Look at the installed version and at the project's queue settings first; each default below can be changed there.

| | Tries again by itself | Waits for the commit | A killed worker |
|---|---|---|---|
| Celery 5 | No. `autoretry_for` or `self.retry()` | No. `delay_on_commit` (5.4, Django) | Loses the task |
| Django tasks (6.0) | No | No. `transaction.on_commit` | Depends on the backend |
| BullMQ | No. `attempts` | No | Runs the job again, once |
| Laravel queue | No, one try | No. `after_commit` | Counts as a try |
| Rails, Solid Queue | No. `retry_on` | No. A setting per class | Marks the job as failed |
| Sidekiq | Yes, 25 times in about 21 days | No. `Sidekiq.transactional_push!` | Loses the job; with Pro's `super_fetch!` runs it again |

## Celery

- A task is confirmed before it runs, so a crash loses it. `acks_late=True` turns this round, and then the task has to stand a second run.
- When the process is killed, the task still counts as confirmed. `task_reject_on_worker_lost` sends it back without a limit: a task that eats all memory kills one worker after another. Since 5.7, `task_retry_on_worker_lost` does the same but counts against `max_retries`.
- On RabbitMQ 4, a quorum queue drops a message after 20 deliveries, and the worker logs nothing.
- **With Redis** the visibility time-out is one hour. A task with a `countdown` or `eta` beyond that is delivered again and again. Use a periodic task that looks for due rows.
- `delay_on_commit` returns no task id. If you need the id, make it yourself and save it first.

## Django tasks

Django 6 brings the interface, not a worker. Without a setting, `ImmediateBackend` runs the task inside the request, so everything seems to work and nothing is in the background. Choose a backend with a worker for production.

## BullMQ

- Without `attempts` there is no second try; without `backoff` it comes at once.
- A job that keeps the CPU busy blocks the lock renewal, counts as stalled and is started a second time. After the second stall it fails for good. Move such work to a separate process.
- Redis needs `maxmemory-policy noeviction` and persistence. A Redis that serves as a cache throws jobs away.
- If you pass your own connection to a `Worker`, set `maxRetriesPerRequest: null` on it.
- Call `await worker.close()` on `SIGTERM`.
- **Version 6** has no `repeat` option any more; use `queue.upsertJobScheduler()`. Move the saved schedules while you are still on version 5, because 6 raises an error when it finds an old one.

## Laravel

- The worker stops a job after 60 seconds, and the queue gives it to another worker after 90 (`retry_after`). Raise both together, and keep the first one smaller, or the job runs twice.
- Workers keep the old code after a deploy. Run `queue:restart`.
- More is in the `laravel` skill.

## Rails

- Without a setting, jobs live in the memory of the web process and are gone after a restart.
- Solid Queue needs its own process, `bin/jobs` or the Puma plugin.
- More is in the `rails` skill.

## For all of them

- **Two layers of retry multiply.** `retry_on` in the job and the retries of Sidekiq, or a retry in the HTTP client inside the job: count the runs.
- A test setting that runs jobs at once (`task_always_eager`, `sync`, `inline`) hides missing commits, arguments that cannot be stored, and the second run. Have one test with the real queue.
- Give each job a name in the log together with its id and the number of the try.
