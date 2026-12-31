# Laravel jobs and schedules

## The defaults that surprise

| Setting | Default | What to do |
|---|---|---|
| `after_commit` in `config/queue.php` | `false` | `->afterCommit()` on the dispatch, or `true` for the connection. That also delays queued mails, listeners and notifications until the commit |
| Tries | 1 | Set `#[Tries(5)]` and a backoff for work that calls other services |
| Worker `--timeout` | 60 seconds | Needs the PCNTL extension |
| `retry_after` | 90 seconds | Must be longer than the longest timeout by several seconds. If it is shorter, a second worker starts the same job while the first still works |
| SQS | No `retry_after` | Set the visibility timeout in AWS |

Older versions use properties (`public $tries = 5;`) in place of attributes. Follow what the project's other jobs do.

## Attempts are used up without an error

`WithoutOverlapping` and `RateLimited` put the job back when it may not run yet. Each time counts as an attempt. With one try, the job fails without ever having worked. Raise the tries, or set a time limit with `retryUntil()` and limit real errors with `#[MaxExceptions(3)]`.

## Write the job so that it may run twice

```php
public function handle(): void
{
    $done = Invoice::whereKey($this->invoice->id)
        ->whereNull('sent_at')
        ->update(['sent_at' => now()]);

    if ($done === 0) {
        return;   // another run was first
    }
    // send
}
```

This marks before sending: after a crash in between, the mail is never sent. If a lost mail is worse than a double one, mark after sending. Decide it on purpose.

- The job stores the model's id and loads the row again when it runs. What changed in between is what the job sees. Pass a value when you need the old one.
- If the row was deleted, the job fails, unless it carries `#[DeleteWhenMissingModels]`.
- Loaded relations travel with the job and make it large. Use `#[WithoutRelations]`.
- `ShouldBeUnique` holds a lock in the cache until the job ends. Without `#[UniqueFor(3600)]` that lock has no end: if it is never released, the job is dropped silently from then on. All servers need the same cache.

## Workers live long

A worker, and Octane too, loads the app once and keeps it.

- New code is not seen until `queue:restart` (or `php artisan reload`) runs in the deploy. A process manager has to start the worker again.
- Static properties and singletons keep their values from one job or request to the next. Never keep the current user, tenant or request in them.

## Schedules

- One cron line runs `schedule:run` each minute. On several servers each task runs on each server until you add `->onOneServer()`. It needs a cache that all servers share.
- `->withoutOverlapping()` holds its lock for 24 hours if the task dies. Give it a time: `->withoutOverlapping(10)`.
- With a `timezone()` that has summer time, a task can run twice or not at all on the day the clocks change. Prefer UTC.

## Tests

`Queue::fake()` shows that the job was sent. It does not run it. Test `handle()` on its own, and call it twice.
