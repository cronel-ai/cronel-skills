# Questions by kind of feature

Use only the parts that fit. Each question is one that is often missed. If the answer is "I don't know", look in the code before you write the risk down.

## Sign-in and accounts
- What is the weakest way back into an account: support by phone, an old email address, a shared inbox?
- What can someone do with a session stolen for ten minutes? Which actions ask for the password or passkey again?
- What still works after a person was removed: tokens, API keys, share links, calendar feeds?

## Several customers in one system
- Where is the customer's id read from? If it comes from the request, who checks it?
- Which paths go around the usual check: exports, search, jobs, caches, reports, support tools?
- Can a customer learn that another one exists, by an error message, a counter or a running number?

## Payments and credits
- What happens when two requests spend the same balance at the same moment?
- Can the price, currency, quantity or discount come from the browser? What about a negative quantity?
- Who can start a refund, up to how much, and who sees it?

## Files and links
- Who can open a shared link after it was forwarded? Does it end? Can it be taken back?
- What opens the file on our side: a preview, a converter, a virus scan? What if that part is attacked?

## Webhooks and calls to other systems
- What if our supplier's account is taken over and the signed messages are real but hostile?
- Can somebody give us an address that points into our own network?
- What do we do when the other side is down for a day? Do we let people in or keep them out?

## Admin and support tools
- Does an admin screen show text that customers wrote? Is it escaped there as well?
- Can one person change prices, rights and logs without a second one noticing?
- When support acts as a customer, does the log show who it really was?

## Public API
- What does one key cost us if it calls the most expensive endpoint all night?
- Can a caller ask for ten thousand items, or nest a query ten levels deep?

## Features with a language model
- Which text in the context was written by somebody else, and what may the model do after reading it?
- See the `prompt-injection` skill.

## Build and delivery
- Who can change what runs in production, and does anybody have to look at it?
- Which secrets can a pull request from a stranger reach?
- If a package we use turns hostile tonight, what can it read on a developer's machine and in CI?

## Honest mistakes
- What is the worst thing a tired colleague can do with one click, and can it be undone?
- When did we last restore a backup?

## Notes on writing it down

- A risk without a place in the code is a feeling. Name the route, table or job.
- "We validate input" is not an answer. Say where, and which test shows it.
- If a fix makes work harder for everyone, people will go around it. Say so and look for a design that takes the risk away: store less, give fewer rights, remove the step.
- Do not publish the page together with the code if it lists open holes. Ask where it should live.
