# Idempotency keys and back-off

## When you make the call

| Result | What to do |
|---|---|
| Connection failed, time-out, 502, 503, 504 | Try again with the same key |
| 429 | Wait as long as `Retry-After` says, then the same key |
| 500 | Not known whether it worked. Look the object up before you decide |
| 409 | Read the body. Often the first attempt is still running: wait, same key |
| Other 4xx | Do not repeat. The request itself is wrong |

- One key belongs to one intent, "pay order 812", not to one HTTP call. Save it with the order before the first attempt, or a restart makes a new key and a second charge.
- Do not put an email address or other personal data in the key.
- Keys end. Stripe's v1 API may forget them after 24 hours, and it answers a repeated key with the first result, even when that was a 500. After that time look up what happened instead of repeating.
- Wait a random time, not a fixed one, or all clients come back in the same second:

```python
import random, time

def call_with_retry(send, tries=5, base=0.5, cap=30):
    for attempt in range(tries):
        try:
            return send()                      # send() uses the saved key
        except Temporary as e:
            if attempt == tries - 1:
                raise
            wait = random.uniform(0, min(cap, base * 2 ** attempt))
            time.sleep(max(wait, e.retry_after or 0))
```

- Retry in one layer only. Three layers with three tries each make 27 calls to a system that is already down. Look for hidden retries in the HTTP client, the SDK and the queue.
- Set a total time limit. The person has left the page after 30 seconds.

## When you accept the call

1. Require the key on calls that create or move something. Keep it per account and per endpoint, so that one customer's key never meets another's.
2. Claim the key first, with a unique constraint. Reading first and writing afterwards lets two requests through.

```sql
insert into idempotency_keys (account_id, route, key, body_hash, state)
values ($1, $2, $3, $4, 'running') on conflict do nothing;
-- one row inserted: you own it, do the work
-- no row: read the existing one and answer from the table below
```

| Existing row | Answer |
|---|---|
| Same body, finished | The stored status and body |
| Same body, still running | 409 |
| Other body | 422 |
| No key sent | 400 |

3. Do the work, store the answer and set `finished` in one transaction. If the work calls another system, pass your key on.
4. A `running` row whose owner died blocks the caller for ever. Give it an end time, and check what was done before you let someone take over.
5. Do not store an answer for a request that failed validation; the caller will correct it and send the same key.
6. Write down how long keys live, and delete old ones.

These status codes come from the IETF draft for the `Idempotency-Key` header (draft 09, November 2026). It is not a standard yet. If the project already answers differently, keep that.
