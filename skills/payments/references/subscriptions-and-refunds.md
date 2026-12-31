# Subscriptions, refunds and disputes

The examples use Stripe. Other providers have the same cases under other names. Check the API version the project uses.

## Fields that moved

From Stripe API version `2025-03-31.basil` on, older examples break or quietly give `undefined`:

```ts
// wrong since basil: subscription.current_period_end, invoice.paid, invoice.payment_intent
// right: each item has its period, and an invoice can have several payments
const ends = subscription.items.data.map((item) => item.current_period_end);
const isPaid = invoice.status === "paid";
const { payments } = await stripe.invoices.retrieve(invoice.id, { expand: ["payments"] });
```

`charge` is gone from the invoice too, and `invoice` from the payment intent. A webhook endpoint has an API version of its own: look at both.

## Who has access

Decide access in one function, from the stored subscription status, not in every screen:

| Status | Access | Note |
|---|---|---|
| `trialing`, `active` | yes | |
| `incomplete` | no | The first payment is open. It ends after 23 hours and cannot be revived; create a new subscription |
| `past_due` | the person decides | A renewal failed. Usually some days of grace with a clear message |
| `unpaid`, `canceled`, `incomplete_expired`, `paused` | no | |

- A paid invoice does not always make the subscription `active`. The account can be set so that older open invoices count as well. Look at both before you extend access.
- `customer.subscription.updated` comes for every small change. Compare old and new state before you send an email or change rights.
- If your endpoint does not answer `invoice.created` with success, invoices can be held back for up to 72 hours. A broken webhook stops income.
- Whether a subscription ends or stays `past_due` or `unpaid` after the last retry is a setting in the dashboard, not in your code. Ask which one is set.

## Changing and cancelling

- Cancelling through the API takes effect at once by default. Most people expect to keep what they paid for: `cancel_at_period_end=true`.
- Show the exact amount before a plan change. Ask the provider for a preview of the next invoice; do not calculate it yourself.
- A cancel button that is harder to find than the buy button brings complaints and, in many places, legal trouble. Ask.

## Failed renewals

- Two different cases: the card was refused (ask for another payment method) and the bank wants a confirmation (send a link where the customer confirms). The same message for both does not help.
- Let the provider do the retries. Your own retry loop next to it charges twice or annoys the bank.

## Refunds

- Refund and cancellation are two decisions and two calls. Ask which one is meant.
- A refund can be `pending`, and it can fail up to 30 days later; then the money is back in your balance and the customer has nothing. Listen for `refund.failed` and tell a person.
- The sum of all refunds must not pass what was captured. Check and write under a lock, because two support people click at the same time.
- The provider's fee is usually not returned. Say so when you present the cost.
- Access after a part refund is a product decision. Ask.

## Disputes

- When a customer disputes a payment, the money leaves your balance first and the discussion follows. Do not send a refund on top.
- There is a deadline for the answer. Alert a person the same day, and keep what proves delivery.

## Testing over time

- Test clocks move a test customer's time forward, so that a renewal, a trial end and a failed yearly payment can be tried in minutes.
- The normal test cards refund at once. There are special ones for refunds that fail later. Use them.

## Card rules (PCI DSS)

Sending the customer to the provider's page keeps your duties smallest. A provider form embedded in your page adds one: under self-assessment A you also have to confirm that scripts on your site cannot attack the payment. Tell the person before choosing, and let the provider or an assessor confirm what applies.
