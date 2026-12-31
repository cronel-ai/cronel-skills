---
name: offline-sync
description: Lets an app save work without a connection and send it later, with a stored queue, safe retries, conflict rules and an honest status on the screen. Use it when a mobile or web app has to work offline, or when edits get lost, doubled or overwritten after reconnecting.
license: MIT
metadata:
  version: "1.0"
---

# Offline sync

The easy half is storing data on the device. The hard half is a write that was sent, but whose answer never came. Design for that case first; the rest follows from it.

1. **Agree on the behavior before the code.** For each kind of write, choose with the person:

   | Kind | Example | Offline |
   |---|---|---|
   | Only online | Payment, last seat in a hall | Say so, keep the input, send nothing |
   | Queued | Note, order line, photo | Saved here, sent later |
   | Can be lost | Read marker, statistics | Newest value only |

2. **Let the screen read from the local database only.** The network fills the database and never the screen. Otherwise there are two truths.
3. **Save the change and its queue entry in one transaction.** Two separate steps lose a write when the app is closed between them.
4. **Make the id on the device** (UUID), for the record and for each operation. The server remembers operation ids and answers a repeat with the first result. Without this, every retry can create a duplicate.
5. **Send in order per record,** with a single sending loop per device. See `references/queue.md`.
6. **Sort the errors.** No connection, timeout, 429 and 5xx: wait and try again with growing, random pauses. 401: renew the session once, keep the queue. Other 4xx: stop retrying this entry, show it to the person, go on with other records.
7. **Choose a conflict rule for each field or record type** and write it down. "Last write wins" by the clock of the phone loses data silently, because phone clocks are wrong. See `references/conflicts.md`.
8. **Show the state.** "Saved on this device", "Sent", "Could not be sent" with a way to repair it. Never show "Saved" for something only the phone knows, if others depend on it.

Traps:

- "Connected" does not mean that the server answers. Decide by the result of the request.
- Background tasks are a bonus, not a promise. Always sync at start and when the app comes back.
- Signing out with a full queue: ask before you delete unsent work, and never send it with the next account.
- An old app version sends old operations after weeks. The server has to understand them or refuse them clearly.

Done when these pass: a write made in airplane mode survives closing the app; an answer lost after the server saved gives one record; two devices edit the same record and the result follows the written rule; one refused entry does not block the others.
