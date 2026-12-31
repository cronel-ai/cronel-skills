---
name: prompt-writing
description: Writes and repairs the instructions a language model gets inside a product, so that one fix does not break other cases. Use it when you write a system prompt, when answers ignore a rule, invent things or come in the wrong form, or when you move an existing prompt to another model.
license: MIT
metadata:
  version: "1.0"
---

# Writing prompts for a product

A prompt grows by one sentence for each complaint, until its rules contradict each other. Most repairs are a removed line, a missing fact or a schema.

1. **Look at the real request,** as it was sent, with everything filled in. Often the prompt is fine, and the document is empty, cut off or the wrong one.
2. **Collect five to ten bad answers and some good ones** before you change a word. The good ones show what a change breaks.
3. **Read the whole prompt for rules that fight each other,** such as "be brief" and "explain every step", and for rules nobody can explain. Take out before you add.
4. **Repair the kind of mistake, not the example.** Give the reason; the model applies it to cases you did not think of.
   ```
   Weak:   Do NOT say "guaranteed" in answers about delivery!!!
   Better: Give delivery times as estimates. Customers have claimed refunds
           because an answer sounded like a promise.
   ```
5. **Say what you want, and what to do when it is not possible:** the goal, the reader, the limits, the form, and "if the text does not say, answer: not stated". Leave the way there to a model that reasons; it rarely needs "think step by step" or a list of thinking steps.
6. **Do not shout.** Capitals and "critical" make current models do the thing too often. Say when it applies: "Search when the question is about an order."
7. **Let the interface guard the form.** If code reads the answer, use the provider's structured output, not "return only JSON". Check in code that the values make sense and that the answer was not cut off.
8. **Mark what is data.** Put documents and user text between tags, long material first and the question last. Tags do not stop an attack; see the `prompt-injection` skill.
9. **Show three to five examples that differ,** also one where the right answer is "nothing found". Models copy an example's length, tone and subject.
10. **Change one thing, then run the same cases** several times, before and after, as in the `llm-evals` skill.

Before you set a temperature, begin the answer for the model or move to another model, read `references/settings-and-models.md`. What worked last year is now refused or silently ignored.

Keep the prompt in version control, next to the exact model version it was tested with. Rules that must hold, such as rights, amounts and limits, belong in code.

Done when the bad cases are right, the good ones still are, and you can give a reason for each sentence that is left.
