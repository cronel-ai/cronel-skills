---
name: webhooks-and-retries
description: Receives and sends webhooks that survive forged, repeated, late and lost events, and makes retried requests safe with idempotency keys and back-off. Use it when you add a webhook endpoint, call an API that can time out, or find that the same event was handled twice.
license: MIT
metadata:
  version: "1.1"
---

# Webhooks and retries

A webhook is a hint that something changed. It can be forged, come twice, come in the wrong order, or not come at all.

1. **Read the sender's rules:** signature, time limit, retries, order. They differ a lot. Stripe tries again for up to three days; GitHub waits ten seconds and never sends again by itself.
2. **Verify the raw bytes, then parse.**
   ```ts
   // Express: this route comes before app.use(express.json())
   app.post("/hooks", express.raw({ type: "application/json" }), (req, res) => {
     const event = verify(req.body, req.headers); // throws -> answer 400
   });
   ```
   A parsed and re-written body has other bytes, so the signature fails. **In any other framework, read `references/raw-body.md` before you write the route.** Use the sender's library. By hand: compare in constant time, accept any of several signatures (keys get replaced), and refuse a signed timestamp older than about five minutes. Do not switch the check off for a test.
3. **Store, then answer, then work.** Save the event under its id with a unique constraint, answer 2xx, and let a job do the work. If saving fails, answer 5xx so that the sender tries again.
   ```sql
   insert into webhook_events (source, event_id, payload)
   values ($1, $2, $3) on conflict (source, event_id) do nothing;
   ```
   Mark the event as done in the same transaction as its effect. If "seen" is written first and the program dies, the retry is thrown away and the event is lost.
4. **Do not trust the order.** An "updated" can arrive before its "created", and timestamps can be equal. Fetch the current object from the sender and save that, or skip versions older than yours.
5. **Catch up.** Add a scheduled job that asks the sender's API what you missed and feeds it to the same handler. Run it after every outage. Look up how far back the sender goes; Stripe lists 30 days.
6. **Calls you repeat:** a time-out does not mean it failed. Make the idempotency key and save it before the first attempt, and use the same key for every attempt. Read `references/idempotency-and-backoff.md` before you write the retry: which errors, how long to wait, how to accept keys yourself.
7. If you send webhooks to others, read `references/sending-webhooks.md`.

Test: the same event twice at the same moment, two events in the wrong order, one changed byte, an old timestamp, a crash after saving and before the work.

Done when these tests pass, and an event that was never delivered still arrives through the catch-up job.
