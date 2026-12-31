| Claim | Source | Version | Checked |
|---|---|---|---|
| SQS: 30 seconds by default, 12 hours at most from the first receive | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | current | 2026-12-31 |
| SQS standard queues can deliver more than once | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html | current | 2026-12-31 |
| SQS FIFO: five-minute deduplication interval | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html | current | 2026-12-31 |
| Dead-letter retention counts from the original time on standard queues | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html | current | 2026-12-31 |
| Celery confirms before running; `acks_late`; `task_reject_on_worker_lost` | https://docs.celeryq.dev/en/stable/userguide/tasks.html | stable | 2026-12-31 |
| Celery: `task_retry_on_worker_lost` since 5.7; RabbitMQ 4 quorum queues drop after 20 redeliveries; `task_always_eager` | https://docs.celeryq.dev/en/stable/userguide/configuration.html | 5.7 | 2026-12-31 |
| Celery with Django: `delay_on_commit` since 5.4, returns no task id | https://docs.celeryq.dev/en/stable/django/first-steps-with-django.html | 5.7 | 2026-12-31 |
| Celery with Redis: one hour; long `eta` is delivered repeatedly | https://docs.celeryq.dev/en/stable/getting-started/backends-and-brokers/redis.html | stable | 2026-12-31 |
| BullMQ: stalled jobs go back to waiting when the event loop is busy | https://docs.bullmq.io/guide/jobs/stalled | current | 2026-12-31 |
| BullMQ: no retry without `attempts`, at once without `backoff` | https://docs.bullmq.io/guide/retrying-failing-jobs | 6.9 | 2026-12-31 |
| BullMQ: `noeviction`, persistence, `maxRetriesPerRequest: null`, closing workers | https://docs.bullmq.io/guide/going-to-production | 6.9 | 2026-12-31 |
| BullMQ 6 has no `repeat`; old schedules raise an error | https://docs.bullmq.io/guide/migrations/migrate-from-v5-to-v6 | 6.0 | 2026-12-31 |
| Django tasks: no worker, `ImmediateBackend` by default | https://docs.djangoproject.com/en/6.1/topics/tasks/ | 6.1 | 2026-12-31 |
| Laravel: one try, 60 and 90 seconds, `after_commit`, `queue:restart` | https://laravel.com/docs/13.x/queues | 13 | 2026-12-31 |
| Rails: `async` adapter, setting per class; Solid Queue has no retries and marks jobs of killed workers as failed | https://guides.rubyonrails.org/active_job_basics.html , https://github.com/rails/solid_queue | 8.1, 1.7 | 2026-12-31 |
| Sidekiq: 25 retries in about 21 days | https://github.com/sidekiq/sidekiq/wiki/Error-Handling | wiki | 2026-12-31 |
| Sidekiq: jobs of a killed process are lost without `super_fetch!`, which is in Pro; `transactional_push!` | https://github.com/sidekiq/sidekiq/wiki/Reliability , https://github.com/sidekiq/sidekiq/blob/main/Changes.md | current | 2026-12-31 |
| `skip locked` fits tables used as a queue | https://www.postgresql.org/docs/current/sql-select.html | 18 | 2026-12-31 |
| `transaction.on_commit` | https://docs.djangoproject.com/en/6.1/topics/db/transactions/ | 6.1 | 2026-12-31 |
| CronJob: `timeZone`, `concurrencyPolicy`, deadline, two or no Jobs; more than 100 missed starts the latest one | https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/ | 1.38 | 2026-12-31 |
| The same page for 1.37 has the new behaviour, for 1.36 and 1.35 the old one | https://v1-36.docs.kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/ and https://v1-37.docs.kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/ | 1.35 to 1.37 | 2026-12-31 |
| GitHub Actions `schedule`: `timezone`, delays, dropped runs, 60 days, default branch | https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows | current | 2026-12-31 |
