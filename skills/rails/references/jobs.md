# Rails jobs and mails

## After the commit

By default `perform_later` and `deliver_later` send at once, also in the middle of a transaction. Turn on waiting in the base class:

```ruby
class ApplicationJob < ActiveJob::Base
  self.enqueue_after_transaction_commit = true
end
```

- **Rails 8.1 ignores the global setting.** `config.active_job.enqueue_after_transaction_commit` in `config/` was deprecated in 8.0 and does nothing in 8.1. There is no error. Look for it, and move it into the class.
- `perform_all_later` respects the setting only since 8.1.2.
- Mails use their own job class. For them, call `deliver_later` in an `after_commit` or after the transaction block.
- If the queue is in the same database as the app, a job is part of the transaction. New apps have Solid Queue in a database of its own, so do not count on that.

## Retries

**Nothing is tried again by itself with Solid Queue.** A job that fails is kept as failed and waits for a person. Say what should happen:

```ruby
class SyncOrderJob < ApplicationJob
  retry_on Net::OpenTimeout, Net::ReadTimeout, wait: :polynomially_longer, attempts: 5
  discard_on ActiveJob::DeserializationError   # the record was deleted in the meantime
end
```

Sidekiq does retry by itself. If you use both `retry_on` and its own retries, count how many runs that makes together.

## A job may run twice

- At a deploy, Solid Queue waits 5 seconds for running jobs (`shutdown_timeout`), then stops them and puts them back. A job that takes a minute starts again from the beginning. Raise the time, or cut the job into small ones.
- In 8.1, a job can `include ActiveJob::Continuable` and work in `step`s, so that it goes on after the last finished step.
- A worker that was killed hard leaves its jobs as failed, not as waiting. Watch the number of failed jobs.
- So look at the state first: `return if order.synced_at?`.

## Which queue runs

- Without a setting, the adapter is `:async`: jobs live in the memory of the web process and are gone after a restart. Look at `config.active_job.queue_adapter` in `config/environments/production.rb`.
- Solid Queue needs a process: `bin/jobs`, or the Puma plugin. Without it jobs pile up and no error is shown.
- The built-in Sidekiq adapter is deprecated in 8.1; the `sidekiq` gem brings its own.
- `limits_concurrency` gives its place free after `duration`, 3 minutes by default, even if the job still runs. Set it longer than the longest run.

## Arguments

Pass the record or its id, never a whole object as a hash. The job loads the row again and sees its newest state. If it needs the old value, pass that value.

## Tests

`assert_enqueued_with(job: SyncOrderJob)` shows that the job was sent. `perform_enqueued_jobs { ... }` also runs it. Run it twice and look at the result.
