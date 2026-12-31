| Claim | Source | Version | Checked |
|---|---|---|---|
| Stripe amounts: CLP has no decimals; ISK and UGX are sent as two-decimal values | https://docs.stripe.com/currencies | current | 2026-12-31 |
| Adyen amounts: CLP and ISK two decimals (differs from ISO), UGX none, KWD three | https://docs.adyen.com/development-resources/currency-codes | current | 2026-12-31 |
| `Intl.NumberFormat` gives 0 decimals for CLP, ISK and UGX | run on this day with `resolvedOptions().maximumFractionDigits` | Node 25.2.1 | 2026-12-31 |
| Test keys have `_test_`, restricted keys start with `rk_` | https://docs.stripe.com/keys | current | 2026-12-31 |
| Fulfilment can be called several times at once; the landing page is not reliable; delayed payment methods | https://docs.stripe.com/checkout/fulfillment | current | 2026-12-31 |
| Subscription statuses, 23 hours for the first payment, settings after the last retry | https://docs.stripe.com/billing/subscriptions/overview | current | 2026-12-31 |
| A paid invoice does not always make the subscription active; 72 hours delay when `invoice.created` fails | https://docs.stripe.com/billing/subscriptions/webhooks | current | 2026-12-31 |
| Cancellation is immediate by default; `cancel_at_period_end` | https://docs.stripe.com/billing/subscriptions/cancel | current | 2026-12-31 |
| Refunds: pending, can fail within 30 days, `refund.failed`, fees not returned | https://docs.stripe.com/refunds | current | 2026-12-31 |
| Disputed amount is taken first; no separate refund while the dispute is open | https://docs.stripe.com/disputes/how-disputes-work | current | 2026-12-31 |
| Test clocks; test cards for refunds that change later | https://docs.stripe.com/billing/testing and https://docs.stripe.com/testing | current | 2026-12-31 |
| Script-attack criterion applies to embedded forms and not to redirects | https://www.pcisecuritystandards.org/faqs/1588/ | PCI DSS 4.0.1, SAQ A | 2026-12-31 |
| Apple requires in-app purchase to unlock features inside an app, with exceptions | https://developer.apple.com/app-store/review/guidelines/ | 3.1.1 | 2026-12-31 |
