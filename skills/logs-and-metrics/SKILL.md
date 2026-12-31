---
name: logs-and-metrics
description: Adds logs that lead to the cause, a few metrics that show the state, and alerts somebody will act on, without secrets or personal data. Use it when you add logging or monitoring, a fault could not be explained from the logs, or an alert fires too often.
license: MIT
metadata:
  version: "1.0"
---

# Logs and metrics

Start from the question at three in the morning: what failed, for whom, since when, and why? Add only what answers it.

1. **Write one line per piece of work, at its end:** what it was, the ids, the outcome, the reason, how long it took. Use named fields, not a sentence. Work that can be cut off needs a line at its start too.
2. **Choose the level by who has to act.** `error`: a person must. `warn`: handled, but it should not become normal. `info`: something changed. Wrong input from a user is not an `error`. Log a failure once, where it is handled.
3. **Carry one id through.** Take it from the `traceparent` header or make it, put it on every line, and send it on with outgoing calls and queued jobs. Show it to the user with the error text.
4. **Name the fields you log.** Never pass a whole request, header set, user or configuration object. Error texts leak as well: a failed command with `https://user:token@host` in it, or SQL with its values.
   ```py
   log.info("mail", body=mask(text[-4000:]))   # cut in the middle of a key, the mask misses it
   log.info("mail", body=mask(text)[-4000:])   # mask first, then shorten
   ```
   Let the logger encode the fields, so that a line break in user text cannot fake a line. Test it: send a made-up key through and search the output.
5. **Keep the metrics few.** Per endpoint or job: count, errors, duration. For everything that can fill up: how full it is, and the age of the oldest waiting item. For a scheduled job: the time of its last success. Durations need a histogram; an average hides the slow tenth.
6. **Give labels only a handful of values.** A user id, an email address or a raw path makes a new series each time. Use `/orders/:id`, not `/orders/8231`.
7. **Alert on what users feel**, and on silence, such as a job that did not run. Each alert says what it means, what to do first and who does it. If nobody acted on it in the last month, change it or delete it.

Changed recently:

- OpenTelemetry announced in March 2026 that span events are deprecated. In new code, record an exception as a log record tied to the current span, not with `RecordException` or `AddEvent`.
- Prometheus has stable native histograms since 3.8. They still need `scrape_native_histograms: true`.

What may be stored about people, and for how long, belongs to the `privacy-basics` skill.

Done when you have caused the failure on purpose, and found its cause with nothing but the id and the logs.
