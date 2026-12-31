# Prompt caching

Checked on 2026-12-31 at the documentation of Anthropic (Claude), OpenAI (GPT) and Google (Gemini). Numbers age. Look them up for your model before you calculate.

## What is the same everywhere

- The cache works on the prompt from its first token on. The first difference ends the match, and all that follows is computed again.
- The provider puts the request in its own order. With Claude it is tools, system prompt, messages. With recent Gemini models some settings and the tools come before the system instruction. So a changed tool, or a changed reasoning setting, can lose the whole cache.
- There is a minimum length, which depends on the model. Below it nothing happens and nothing is reported.
- An entry lives for minutes to hours, not for good.
- The usage field is the only proof.

## What differs

| Question to look up | Why it matters |
|---|---|
| Is it automatic, or do you mark the place? | A mark after a part that changes each time never gives a hit. |
| Does writing cost more than plain input? With some it does. | Then a prompt that is used once gets dearer through caching. |
| How long does an entry live, and does a hit renew it? | With one request an hour, a short lifetime means you only pay for writing. |
| Is there a key or an address that steers requests to the same cache? | Without it, much traffic can spread over machines and miss. |

When a write costs more, count: with a price of 1.25 for a write and 0.1 for a read, against 1 for plain input, two uses cost 1.35 instead of 2. One use costs 1.25 instead of 1. At a price of 2 for a write you need three uses.

## What breaks it in practice

- Time, request id, user name or a random example near the top.
- Tools in changing order, or JSON whose keys are written in changing order.
- Adding or removing tools in the middle of a conversation.
- Changing the system prompt, the tools or an old message during a conversation. This costs more than the cache: several current Claude models answer 400 when their earlier reasoning no longer fits, and newer GPT models drop it. Add new instructions at the end, and use the provider's own compaction. If you must shorten the history yourself, do it rarely, in one large step, and read the provider's page on what to do with the reasoning you keep.
- With Claude, more than 20 new blocks since the last mark, for example after many tool calls in one turn. The search looks back no further. Set a second mark.
- Switching the model in the middle. Each model has its own cache.
- Sending fifty requests at once with a new prompt. An entry can be read only after the first answer has begun. Send one, wait for its start, then send the rest.

## Finding the break

1. Send the same request twice within a minute. If the second shows no cached tokens, the length or the mark is wrong.
2. If that works but real traffic misses, save two complete requests in a row, as sent, and compare them. The first difference is the cause.
3. Follow the share of cached input per feature over time. Set an alarm for a fall: one harmless change to a prompt can multiply the bill.

## Long conversations and agents

Each turn sends everything before it again, so the cost grows with the square of the length. Caching makes this cheaper but does not end it.

- Cut large tool results before they enter the conversation. Store the full text in a file and keep the path.
- Start a new conversation for a new task.
- Give a separate step with much reading its own conversation, and take back only the result.

## Privacy

A cache is separate per organization or project, not per one of your customers. The content is not shown to others, but do not put one customer's data into the common beginning of all requests.
