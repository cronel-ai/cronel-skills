---
name: llm-cost
description: Lowers what a language model feature costs by measuring where the tokens go, keeping the prompt cache working and choosing the model per step by test. Use it when an API bill grows, before you scale up a feature or an agent, or when you plan a large batch of model calls.
license: MIT
metadata:
  version: "1.0"
---

# LLM cost

The bill is calls × tokens × price, and nearly always one part leads. Find it before you change anything: a shorter prompt saves nothing when the money goes into hidden reasoning or repeated calls.

1. **Log every call:** feature, step, model, plain input, cache reads, cache writes, output, reasoning, retries. The numbers are in the response's usage field. Do not estimate from characters; providers and models count tokens differently.
2. **Sum by feature and step, then sort.** Look for: the whole history sent at each turn, tool definitions nobody uses, long tool results that stay in the conversation, retries, and output nobody reads.
3. **Remove calls first.** A rule in code, a stored answer, one call instead of three. Then remove tokens: cut tool results at the source, load tool definitions when needed, send the relevant part and not the whole file.
4. **Get the cache right.** A cache matches the beginning of the prompt, exactly. So: what never changes first, what changes last.
   ```
   Breaks it:  "Today is 2026-12-31 14:03. You are ..." + tools + question
   Keeps it:   tools + instructions + documents + question with the date
   ```
   Then look at the cached tokens in real traffic. Below a minimum length nothing is cached, and no error tells you. With some providers, writing to the cache costs more than plain input. Read `references/caching.md` first.
5. **Choose the model per step, by test.** Run the same cases on a cheaper model and on a lower reasoning setting. Compare the cost per *solved* case, with retries. A cheap model that needs three tries is not cheap. See the `llm-evals` skill.
6. **Send what can wait as a batch.** Several large providers take about half the price for answers within a day. Try one request live first. Match results by your own id, since the order can differ, and handle those that expired.
7. **Set limits before you need them.** A maximum of steps and of money per task, a budget per customer, a spending limit at the provider, and an alarm on the daily sum. Retry only what can succeed, with growing pauses.
8. **Handle the output limit.** Reasoning tokens count as output with several providers. A low limit can end the answer before any text appears, and you still pay. Check the stop reason. For shorter output, ask for the form you need, not "be brief".

Prices, minimum lengths and lifetimes change often. Read the provider's pricing page now, and write the date next to each number you use.

Done when you can show cost per solved case before and after, on the same cases, with quality no lower than the person accepts.
