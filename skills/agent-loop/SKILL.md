---
name: agent-loop
description: Builds the loop in which a language model calls tools until a task is done, with every way of stopping handled, tool results returned correctly, limits, approvals and a safe restart. Use it when you write or repair an agent or a chatbot with tools, or when one stops early, repeats itself, forgets, or gets a 400 error after a few turns.
license: MIT
metadata:
  version: "1.0"
---

# The agent loop

The loop is ten lines. What breaks is around it: a cut-off answer, a changed history, a second payment after a restart. The interfaces changed a lot in 2026, so the provider's current documentation decides, not your memory.

1. **Ask if you need a loop.** If the steps are known, write them in code and call the model inside a step.
2. **Before you write a request, read `references/providers.md`** and the provider's own page on tools. If the SDK has a tool runner, use it unless you need approvals or your own order.
3. **Only ever add to the history.** Send back each answer of the model whole and unchanged, also reasoning parts that look empty. Keep the system prompt and the tool list as they were at the start.
   ```python
   # wrong: changes what the model already reasoned about
   system = f"Today is {now}. {rules}"; messages = messages[-20:]
   # right: new facts go to the end
   messages.append(user(f"It is now {now}."))
   ```
   A change loses the prompt cache. Several current models also drop their reasoning or refuse the request.
4. **Answer every tool call, all in the next message.** A call you did not run gets a result too: "Not run: the call before it failed."
5. **Give each reason for stopping its own branch.** Only "finished" is success.

   | Reason | Do |
   |---|---|
   | Wants tools | Run them, go on |
   | Cut off by the output limit | Raise the limit, ask again; never run a half-written call |
   | Paused | Send it back, go on |
   | Refused (often with HTTP 200) | Tell the person |
   | Context full | See `references/long-runs.md` |
   | Anything else | Stop and log |

6. **Give the model errors it can use,** as a tool result: what was wrong, what to send. A lost login or a bug of yours ends the loop instead.
7. **Set limits in code:** steps, time, money, and the same call with the same arguments three times. When one is reached, report what is done and what is not. The last text is not a result.
8. **Approve in code, on the exact arguments,** before anything is sent, paid or deleted. A sentence in the prompt is not a barrier.
9. **Before the loop runs longer than one request, read `references/long-runs.md`.** Without an operation id, a restart does the last step twice.

Test with a fake model that plays: two calls of which one fails, an answer cut off inside a call, a refusal, an endless loop, and a kill between an effect and its record.

Done when these five end as planned, and one run can be followed step by step in the log.
