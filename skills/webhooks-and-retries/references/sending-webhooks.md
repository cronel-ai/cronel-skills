# Sending webhooks to your customers

- **Follow an existing format.** Standard Webhooks defines the headers `webhook-id`, `webhook-timestamp` and `webhook-signature`, and signs `id.timestamp.body`. Libraries for receivers exist, so your customers write less code.
- **Write the event in the same transaction as the change** (an outbox table), and let a job send it. Sending from the request loses events when the program dies, and announces changes that were rolled back.
- **The id stays the same in every attempt;** the attempt's timestamp and signature are new each time.
- **Retry for days, not minutes,** with growing waits and a random part. A customer's weekend outage should not lose events. Count only 2xx as delivered. On `410 Gone` stop sending. Respect `Retry-After`.
- **Do not let one dead endpoint block the others.** One queue or limit per endpoint, a time-out of a few seconds, and a pause after many failures, with an email to the customer.
- **Send little.** The type, the id of the object and its version are often enough; the receiver fetches the rest with its own rights. Then a wrong address does not leak data.
- **Let keys change without a gap.** Sign with the old and the new key for some days. Show a key once.
- **Give people a way to help themselves:** a log of recent deliveries with status and response, a "send again" button, an endpoint that lists events since a given id, and a test event.

## The address is an attack

A customer chooses the URL, and your server calls it from inside your network.

1. Only `https`. No user name or password in the address.
2. Look up the name, refuse private, loopback, link-local and cloud metadata addresses (IPv4 and IPv6), and connect to the address you checked. Checking the name and connecting later lets it change in between.
3. Do not follow redirects.
4. Better still: send from a separate network or through an outgoing proxy that cannot reach your internal systems.
5. Do not show the full response body in the delivery log. It may come from a place the customer should not see.

## Test

- An endpoint that hangs, one that answers 500 for a day, one that answers with a redirect to `http://169.254.169.254/`.
- A change that is rolled back sends nothing.
- A crash after sending and before noting it sends the event again, with the same id.
