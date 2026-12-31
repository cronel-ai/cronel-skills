| Claim | Source | Version | Checked |
|---|---|---|---|
| SQS: 30 seconds by default, 12 hours at most from the first receive | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | current | 2026-12-31 |
| SQS standard queues can deliver more than once | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html | current | 2026-12-31 |
| SQS FIFO: five-minute deduplication interval | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html | current | 2026-12-31 |
| Dead-letter retention counts from the original time on standard queues | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html | current | 2026-12-31 |
| Celery confirms before running; `acks_late`; `task_reject_on_worker_lost` | https://docs.celeryq.dev/en/stable/userguide/tasks.html | stable | 2026-12-31 |
| Celery with Redis: one hour; long `eta` is delivered repeatedly | https://docs.celeryq.dev/en/stable/getting-started/backends-and-brokers/redis.html | stable | 2026-12-31 |
| BullMQ: stalled jobs go back to waiting when the event loop is busy | https://docs.bullmq.io/guide/jobs/stalled | current | 2026-12-31 |
| `skip locked` fits tables used as a queue | https://www.postgresql.org/docs/current/sql-select.html | 18 | 2026-12-31 |
| `transaction.on_commit` | https://docs.djangoproject.com/en/6.1/topics/db/transactions/ | 6.1 | 2026-12-31 |
| CronJob: `timeZone`, `concurrencyPolicy`, deadline, two or no Jobs; more than 100 missed starts the latest one | https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/ | 1.38 | 2026-12-31 |
| The same page for 1.37 has the new behaviour, for 1.36 and 1.35 the old one | https://v1-36.docs.kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/ and https://v1-37.docs.kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/ | 1.35 to 1.37 | 2026-12-31 |
| GitHub Actions `schedule`: `timezone`, delays, dropped runs, 60 days, default branch | https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows | current | 2026-12-31 |
