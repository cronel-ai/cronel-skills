# Queues and schedules: defaults that surprise

Look at the version the project uses before you rely on one of these.

## Queues

| System | What to know |
|---|---|
| Amazon SQS | Visibility time-out is 30 seconds by default and can be extended to 12 hours at most, counted from the first receive. FIFO queues drop duplicates only within five minutes |
| SQS dead-letter | On standard queues the message keeps its original age. Give the dead-letter queue a longer retention than the source, or messages vanish before anyone looks |
| Celery | By default a task is confirmed before it runs: a crash loses it. `acks_late=True` turns this round, and then the task has to stand a second run. When the process is killed, it still counts as confirmed unless `task_reject_on_worker_lost` is set |
| Celery with Redis | Visibility time-out is one hour. A task with a `countdown` or `eta` beyond that is delivered again and again. Use a periodic task that looks for due rows |
| BullMQ | A job that keeps the CPU busy blocks the lock renewal, counts as stalled and is started a second time. Move such work to a separate process |

### A queue in PostgreSQL

```sql
update jobs set state = 'running', started_at = now(), attempts = attempts + 1
where id = (
  select id from jobs
  where state = 'ready' and run_at <= now()
  order by run_at
  for update skip locked
  limit 1
)
returning *;
```

Commit at once and work outside this transaction. A second job sets rows back to `ready` when they have been `running` for longer than the limit, and to `dead` after the last attempt.

## Schedules

**Time zone.** Where clocks change, 02:30 does not exist on one day and comes twice on another. Schedule in UTC, or keep away from 00:00 to 03:00 local time. The 31st does not exist in every month.

**Full hours.** Everybody starts at minute 0. Take an odd minute.

**Kubernetes CronJob**

```yaml
spec:
  schedule: "17 4 * * *"
  timeZone: "Europe/Berlin"       # TZ= inside schedule is refused
  concurrencyPolicy: Forbid       # the default is Allow
  startingDeadlineSeconds: 3600   # below 10 it may never start
```

- Once in a while Kubernetes makes two Jobs, or none, for one time. `Forbid` does not replace a job that can stand being repeated.
- After more than 100 missed times, versions up to 1.36 stop starting the job and only log an error. The documentation for 1.37 and later says that it starts one run for the latest missed time. Older runs are not made up in either case.

**GitHub Actions**

- `schedule` now accepts `timezone` next to `cron`; without it, UTC.
- Runs can be late at busy times, above all at the full hour, and some are dropped.
- In a public repository the schedule is switched off after 60 days without activity.
- It runs the latest commit of the default branch, so a change on another branch does nothing.

**A timer inside the web server** runs once per server and not at all while the server sleeps. Take a lock in the database that ends by itself, or move the schedule out.

## Missed and overlapping periods

```python
start = last_successful_end()                  # saved by the last good run
end = now() - timedelta(minutes=5)             # leave late rows for the next run
for day in split_by_day(start, end):
    process(day)                               # start <= t < end, never both ends
    save_successful_end(day.end)
```

After an outage this catches up by itself, and nothing is counted twice at the border.
