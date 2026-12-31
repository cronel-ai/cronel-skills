---
name: clarify-request
description: Turns an unclear request into a short statement of what will be built, with the assumptions written down and only the questions that change the work. Use it when a request can be read in more than one way, leaves out something you need, or is only one line long.
license: MIT
metadata:
  version: "1.1"
---

# Clarify the request

Agents rarely misunderstand a request completely. They fill a gap with something plausible and do not mention it. So make the gaps visible before you build.

1. **Say it back** in one or two sentences: who will do what, and what is different afterwards. Use the person's words, not technical ones.
2. **Look for the answer yourself first.** Read the code, the documents and earlier decisions. How a similar feature in this project behaves is usually the answer.
3. **List the gaps that are left.** Look at these places, because this is where they hide:
   - words with two readings ("latest", "active", "user", "delete", "all");
   - what happens when there is nothing, too much, or an error;
   - who may do it, and who may see it;
   - what must not change;
   - what was *not* asked for, but could be expected.
4. **Sort each gap.**
   - Either reading leads to the same work: forget it.
   - One reading is clearly more likely, and a wrong guess is cheap to change: choose it and write the assumption down.
   - A wrong guess costs a lot, or cannot be undone: ask.
5. **Ask at most three questions, all at once.** Each one names the choices, says which you would take, and what depends on it. "Should deleted orders stay visible to the customer? I would hide them; keeping them needs one more column." Do not ask what the person cannot know, such as the name of a function. If more than three such gaps are left, it is a plan and not a request yet: say so, and use the `plan-interview` skill.
6. **Go on with what does not depend on the answers.**

If nobody can answer now, take the reading that is easiest to change later, and put the assumption at the top of your report.

Done when a person who reads your statement could say "no, not that" before any code exists.
