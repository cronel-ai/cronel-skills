| Claim | Source | Version | Checked |
|---|---|---|---|
| Stripe: raw body, five-minute tolerance, several signatures while keys change, no promised order, equal `created` times, duplicates, retries up to three days in live mode | https://docs.stripe.com/webhooks | current | 2026-12-31 |
| Stripe: missed events can be listed for 30 days; the JSON middleware goes after the webhook route | https://docs.stripe.com/events/manage-webhook-endpoints | current | 2026-12-31 |
| `express.raw` in a webhook route | https://docs.stripe.com/events/set-up-events | current | 2026-12-31 |
| GitHub: answer within ten seconds | https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks | current | 2026-12-31 |
| GitHub: failed deliveries are not sent again automatically | https://docs.github.com/en/webhooks/using-webhooks/handling-failed-webhook-deliveries | current | 2026-12-31 |
| Header names, signed content, retries over days with jitter, 410, `Retry-After`, constant-time comparison | https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md | main | 2026-12-31 |
| 400, 409 and 422 for idempotency keys; fingerprint of the body | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ | draft 09 | 2026-12-31 |
| Stripe v1 replays the first result, also a 500; keys may go after 24 hours; failed validation is not stored | https://docs.stripe.com/api/idempotent_requests | current | 2026-12-31 |
| A 500 has an unknown outcome; look the object up | https://docs.stripe.com/error-low-level | current | 2026-12-31 |
| Random waits spread the load better than fixed ones | https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/ | current | 2026-12-31 |
