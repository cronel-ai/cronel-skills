---
name: usage-events
description: Adds the few product events that answer a question, named like the ones that exist, sent once, when the thing has really happened, and without personal data. Use it when you add tracking or analytics to a feature, sign-up or checkout, or when the numbers are doubled, missing or do not match the database.
license: MIT
metadata:
  version: "1.0"
---

# Usage events

People make decisions with these numbers. A missing event gets noticed; an event that fires at the wrong moment is a wrong answer that nobody notices.

1. **Start from the question.** "Do teams that import a file stay longer?" Write down the number that answers it. If the database already knows it, no event is needed. A feature usually needs one to three, sometimes none.
2. **Read what exists:** the project's own tracking function, the list of events, the spelling. Follow them. A new property on an existing event is better than a second, similar event.
3. **Send it when it has happened, not when it was asked for.**
   ```tsx
   <button onClick={() => { track("order_placed"); submit(); }}>   // wrong: also counts failures

   const order = await placeOrder(input);                          // right: on the server, afterwards
   track("order_placed", { order_id: order.id, item_count: order.items.length });
   ```
   What has to be exact comes from the server; blockers swallow events from the browser. If both send it, it counts twice.
4. **Send it once.** Not while rendering. In an effect only for "was seen", and with a guard: React's Strict Mode runs effects twice in development, and a new dependency repeats them. For retries pass an id made from the thing itself, if the tool removes repeats. Page views are counted automatically or by hand, never both.
5. **Get the person right.** After sign-in, identify with the internal id, the same in browser and server. At sign-out, reset; otherwise the next person there continues as the last one. Never identify with `"null"` or a constant; some tools then merge everybody.
6. **Send no personal data.** No email, name or free text, and no address of a page that contains them. Choose the properties one by one. Before the person has agreed, send nothing where the project asks for consent: the `privacy-basics` skill.
7. **Tracking must not break the product.** A failed call never holds up the action.
8. **Do not rename or remove an event in use.** Reports keep running and show zero. Add the new one beside it, and say so.

Before you change page views, sign-out, repeats or the setup of Google Analytics, PostHog, Mixpanel or Amplitude, read `references/tools.md`.

Stop and ask before you add a tool or send data to a new company.

Try it with the network panel or the tool's debug view: do it once, let it fail, press twice, reload, sign out and in as someone else.

Done when each try gave the number of events you expected, and you hand over a short table: event, when it fires, properties, the question it answers, and what is still not measured.
