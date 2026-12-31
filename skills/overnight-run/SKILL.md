---
name: overnight-run
description: "Prepares and carries out long work that nobody is watching: what may be done alone, where to stop, how to collect questions, and a report to read in the morning. Use it when the person leaves you to work alone, overnight, over a weekend or through a long list of tasks."
license: MIT
metadata:
  version: "1.0"
---

# Overnight run

While nobody is watching, a question costs hours and a mistake can grow for hours. Prepare for both before the person leaves.

**Before they go**

1. **Agree on the list and its order,** with "done when" for each task. Add enough for the case that some of them get stuck.
2. **Agree on the limits:** what you may do alone, what you may prepare but not carry out, what you must not touch. If it is not said, then: nothing is published, sent, paid, merged into the main line or deleted for good.
3. **Ask your questions now.** Go through the list and look for the point in each task where you would have to ask.
4. **Try the ground.** Run the build and the tests once. Check sign-ins, free disk space, and whether the computer goes to sleep. A failure here is worth ten minutes now or the whole night later.

**While you work**

5. **One task, one branch, small commits.** After each task, write down in a file: finished, tried, next. If you are cut off, the file is where you continue.
6. **When you need an answer,** write the question down with your suggestion, leave that task in a clean state, and take the next one that does not depend on it. Do not guess where the limit says ask.
7. **Try something three times at most.** After that, note what you learned and move on. Watch for work that only looks like progress: the same error, the same file changed back and forth.
8. **Stop everything** when the main tests break and you cannot repair them, when the disk or a budget is nearly used up, or when something behaves as if somebody else were changing it too.

**The report,** short enough to read with a coffee:

- what is finished, and how it was checked;
- what waits for a decision, each as a question that can be answered with one word;
- what did not work, and what you know about it;
- what you did that they would not expect.

Put decisions first. Do not call something finished because the night is over.
