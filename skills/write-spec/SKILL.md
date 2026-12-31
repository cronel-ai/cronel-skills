---
name: write-spec
description: Writes a short specification that says what will change, what will not, and how anyone can see that it is finished. Use it when a feature is bigger than one sitting, when more than one person or agent will build it, or when the person asks for a plan, a spec or requirements.
license: MIT
metadata:
  version: "1.1"
---

# Write a specification

A specification is good when two people who read it build the same thing. It describes behaviour that can be seen from outside, not code.

1. **Read before you write.** Find how the project does something similar, and the decisions already taken. A specification that ignores them will be rewritten.
2. **Write these parts, in one or two pages:**
   - **Problem:** who has it, when, and what they do today. No solution yet.
   - **Outcome:** what is true afterwards, in one or two sentences.
   - **Behaviour:** what the person sees and does, step by step, with one real example including its values.
   - **Limits:** empty, too many, not allowed, failed half way, two at once. Write what happens for those that apply.
   - **How we will know it helped:** one number or observation, where it comes from, what it is today and when someone looks. Ask the person; do not make the number up. Leave this out for a small fix.
   - **Not included:** what a reader could expect but will not get. This part prevents the most arguments.
   - **Done when:** five to ten statements that are each true or false.
   - **Open questions:** each with who can answer it, and what you assume until then.
3. **Test each "done when".** Could someone who did not write the code check it in a few minutes? "Fast" fails; "the first 50 rows are visible within one second with 100,000 orders" passes. Take numbers from the person or from a measurement. A number you made up is marked as an assumption.
4. **Name what is hard to undo:** stored data, public addresses, prices, messages that are sent. These need a decision by a person before work begins. Describe two ways that really differ and say why the chosen one wins. A weak second one, added for show, does not count.
5. **Cut.** Take out every sentence that would not change what somebody builds. Move technical choices that nobody has to approve into the tasks.
6. **Let somebody read it who was not there,** a person or a fresh session, with the document and nothing else. Ask them what will be built. Where their version differs from yours, the text has a gap.
7. **Have it agreed** by the person before anything is built, and keep it next to the code. When the behaviour changes during the work, change the specification in the same change.

Done when the person has agreed to "outcome" and "not included", and every question that blocks the start has an answer.
