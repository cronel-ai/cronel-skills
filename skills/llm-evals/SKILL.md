---
name: llm-evals
description: Measures a feature that uses a language model with real cases, checks in code and a comparison to the version before. Use it when you change a prompt, a model or retrieval, when answers are "sometimes wrong", or before you ship a feature whose output is generated text.
license: MIT
metadata:
  version: "1.1"
---

# LLM evals

"I tried it and it looks better" is one sample from a system that answers differently each time. A small fixed set of cases, run the same way before and after, tells more.

1. **Say what a wrong answer costs,** and turn it into a few yes-or-no questions: Is the total right? Is a source named? Did it refuse what it has to refuse? "Is the answer good?" cannot be measured.
2. **Collect 20 to 50 real cases first.** From logs, support tickets, bug reports, with personal data removed. Add the odd ones: empty input, another language, a question it should not answer, an attack. Mark invented cases. If there are no real ones, ask the person for ten.
3. **Read the outputs before you write a check.** Read 20 by hand and note the kinds of failure. They tell you what to check. In a run of several steps, note the *first* thing that went wrong.
4. **Check in code whatever code can check:** valid JSON, the right number, the right tool called with the right arguments, a forbidden word, a source that exists, length, time, cost. Try each check on a right answer in other words and on a known wrong one. Use a model as judge only for the rest, and test the judge first, as `references/judge.md` says.
5. **Measure the current version before you change anything.** Without that baseline a score of 82% says nothing.
6. **Change one thing, then run the same cases several times,** three at least. Compare case by case: which got better, which got *worse*? An average hides that a fix for one group broke another. If the difference is no larger than between two runs of the same version, there is no difference.
   ```
   case                 before   after
   refund, two items     1/3      3/3
   refund, no receipt    3/3      0/3   <- look here
   ```
7. **Hold some cases back.** Do not look at them while you change the prompt. If the score rises only on the cases you worked with, you fitted the prompt to them. Never paste cases into the prompt as examples and then count them.
8. **Keep each failure from real use as a new case,** with its date and the reason. Run a small set for every change to prompt, model or tools, and set a limit that stops the release.

Write next to each result: model and version, settings, version of the prompt and of the cases, number of runs. Name the exact model version, not "latest".

Done when someone else can repeat the run with one command, and you can name the cases that got better, those that got worse, and the noise.
