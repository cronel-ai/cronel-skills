---
name: payments
description: Builds one-time payments, subscriptions, refunds and failed-payment handling in the provider's test mode, with the provider's events as the truth. Use it when you add a checkout, plan, trial, cancellation, refund or a price in another currency, or when you fix a billing bug.
license: MIT
metadata:
  version: "1.1"
---

# Payments

The provider knows what was paid. The browser, the return page and your own guess do not.

1. **Test keys only,** for new work with Stripe from a sandbox of its own. Check which kind of key is set before the first call, without printing it (`case "$KEY" in *_test_*) echo test;; *) echo "not test";; esac`). With a live key, stop. No live charge, refund, cancellation or price change without the person's yes to that customer and that amount.
2. **Never touch card numbers.** Use the provider's page or its fields. No card data in your forms, logs or tickets. In tests, only the provider's published test numbers.
3. **Selling digital goods inside a mobile app?** Read the store's current rules first; often the store's own purchase system is required.
4. **Amounts are whole numbers in minor units, stored together with the currency.** The server takes the price from its own catalogue, never from the request. Take the number of decimals from the provider's table, not from ISO or `Intl`:

   | Amount | `Intl` decimals | Stripe | Adyen |
   |---|---|---|---|
   | 5,000 CLP | 0 | `5000` | `500000` |
   | 5,000 ISK | 0 | `500000` | `500000` |
   | 5,000 UGX | 0 | `500000` | `5000` |

   When you split or discount, round once and give the remainder to one line, so that the lines add up.
5. **Deliver from one function.** `fulfil(payment_id)` asks the provider for the payment, checks status, amount and currency, and delivers once, even when it is called twice at the same moment. Call it from the webhook; the customer may never reach the return page. "Completed" is not always "paid": a bank debit can settle or fail days later, with an event of its own (`checkout.session.async_payment_succeeded` or `…_failed`). See the `webhooks-and-retries` skill.
6. **Send an idempotency key** with every call that creates something, saved with the order before the call.
7. **Keep your own list** of money movements with the provider's ids. Add rows, never change them. Compare it with the provider every day.
8. **Give the program a key with only the rights it needs:** at Stripe `rk_`, not `sk_`.
9. Before you write code for plans, renewals, invoices, refunds or disputes, read `references/subscriptions-and-refunds.md`. Stripe moved fields that most examples still use.

Stop and ask: how long access lasts after a failed payment, who may refund and up to what amount, tax, invoices, legal rules on cancelling. Tax and law belong to an accountant or a lawyer.

Done when these ran with test keys and you can show the result: paid, declined, bank confirmation needed, paid later, failed later, event sent twice, renewal failed and recovered, cancelled, part refund, refund that fails.
