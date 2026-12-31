---
name: threat-model
description: Writes a one-page threat model before sensitive code, covering what is worth protecting, who could want it, where data crosses a border, what could go wrong, what is done about it and which risk stays. Use it before you build login, payments, file sharing, admin tools or a public API.
license: MIT
metadata:
  version: "1.0"
---

# Threat model

One page, before the code. It is worth writing only if it changes the design. If no task or decision comes out of it, it was a form.

1. **Say what you look at,** in two lines, and what you leave out. Take the entry points from the code, not from memory: routes, jobs, webhooks, uploads, admin screens, scripts, support tools.
2. **Name three to six things worth protecting,** as the worst outcome in the product's own words. "A clinic sees another clinic's patients" helps; "loss of confidentiality" does not.
3. **Name who could do harm,** and what they already have: a stranger, a signed-in customer who is curious about the neighbour, someone with a stolen session, a former employee, a hijacked package or supplier, a colleague who makes a mistake. Drop those that do not fit.
4. **Mark the borders** where data passes to a part that trusts it more. A text sketch is enough:
   ```
   browser -> API -> database
   provider -> webhook -> job -> database
   customer text -> admin screen      (often forgotten)
   ```
5. **At each border, ask five things.** Can the sender pretend to be somebody else? Can the data be changed, repeated or sent out of order? Can they see more than their own? Can they make it slow or expensive? Could we tell afterwards who did it? Write each finding as one sentence: *who* does *what*, through *where*, and gets *what*. More questions by kind of feature: `references/questions.md`.
6. **Keep the five to seven that hurt most** and are easiest to do. Do not invent percentages. Give each an answer: change the design, reduce, or accept.

   | What could happen | What we do | How we prove it |
   |---|---|---|
   | A customer changes the id in a download link and gets another customer's file | Look the file up by id and account | Test: account B gets "not found" for A's file |
   | Someone sends an old payment event again | Store event ids, refuse old timestamps | Test: same event twice, one booking |

7. **Write down what stays:** the risk, why it stays, who accepts it, and what would make us look again. You cannot accept a risk. Only the person can, by name.

Turn every "what we do" into a task with its test. Keep the page next to the code, and open it again when an entry point, a new outside service or a new kind of data is added.

Stop and ask when a risk concerns money, health, children or the law, or when the best answer is not to build the feature.

Done when each of the top risks has a task with a test, or a name next to it.
