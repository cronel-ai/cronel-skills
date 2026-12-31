---
name: delegate-work
description: Hands a part of the work to another agent with everything it has to know, and checks the files that come back instead of the report. Use it when you are about to start a subagent or several helpers, when a long search would flood the conversation, or when the person asks you to share out the work.
license: MIT
metadata:
  version: "1.0"
---

# Delegate work

A helper usually starts with an empty conversation. It knows what you write down, and its report is a claim.

1. **First ask whether to do it at all.** Do it yourself when explaining takes as long as doing, when the parts wait for each other or change the same files, or when you would have to read everything again to judge the result. Helpers cost more in total, not less. They are worth it for a search whose details nobody needs, for parts that are really independent, and for a reader with fresh eyes.
2. **Cut it** so that each part has its own files and can be checked alone. Keep it flat: helpers do not start helpers.
3. **Write the brief:**
   - the goal, and what the result is for;
   - where to look, and what you have ruled out;
   - exact names, copied and not retold: fields, paths, error texts, values;
   - the limits the person set and the project's rules. Some helpers do not load the project's instruction file;
   - what it may change, and that it does not commit, push, delete or install unless you say so;
   - what comes back, with which proof, and that "not found" and "not finished" are good answers.

   Wrong: "Fix the export tests."
   Right: "`test/export.test.ts` fails since commit `a1b2c3d`: `paid_at` is empty. Find the cause. Change only `src/export/`, not the test. Return the cause and the output of `npm test -- export`."

   Mark a guess as a guess, or you will get it back confirmed.
4. **Note the start:** `git rev-parse HEAD` and `git status --short`. If the helper works in a checkout of its own, check that it holds your latest commits. Some tools start it from the server's main branch, without your unpushed work.
5. **Keep a list** outside the chat: part, helper, state, commit. After an interruption, read it and `git log` before you hand out anything again.
6. **Check the files, not the report.** Look at the diff against the commit you noted, and at new files. Run the check yourself. An empty answer is a failed attempt, not "nothing found".
7. **Join the parts.** When two reports contradict each other, look it up yourself. Then run all tests: two good parts can break together.

When a part fails, improve the brief once. After a second failure, do it yourself.

A helper may do only what the person has allowed you. Stop and ask before you start many at once, or let one do something that cannot be undone.

Done when you have seen the proof for every part, no helper is still running, and your report says what was not checked.
