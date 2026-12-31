---
name: split-into-tasks
description: Splits a feature or a plan into small tasks that can each be merged on their own, in an order that shows the risky part first. Use it when work is too large for one change, when several people or agents will share it, or when the person asks for tickets or steps.
license: MIT
metadata:
  version: "1.1"
---

# Split into tasks

Split by what a user or a caller can see, not by layer. "The table", "the endpoint" and "the screen" are three tasks that are worth nothing until the last one is finished.

1. **Find the thinnest path** through the whole feature that does something real: one kind of item, one screen, the simplest rule. That is the first task.
2. **Put the largest doubt next.** Whatever could make the plan wrong (an outside service, a speed limit, old data) is tried early, even in a rough form.
3. **Add the rest as separate steps** on top of the path: more cases, errors, permissions, polish.
4. **Check each task against five questions:**
   - Can it be merged alone while everything still works? Unfinished parts stay behind a switch.
   - Is it one sitting of work, and one change that somebody can review?
   - Does it say how to see that it is done?
   - Can somebody start it who has read only this task? Give the files, the decisions and the traps. Where one task provides what another uses, write the same exact names, fields and types into both.
   - Does it touch the same files as another task that could run at the same time? Then order them or merge them.
5. **Write down what waits for what,** and only real reasons. A task that needs a result from another waits. A task that would merely be nicer afterwards does not. Mark the tasks that can run side by side.
6. **Take wide changes apart,** for example to stored data or to a function that is used everywhere: add the new form next to the old one, move the data or the callers in batches, then remove the old form. Each is a task of its own, and everything works after each.
7. **Compare with the plan.** Every "done when" of the plan belongs to a task. Every task belongs to something in the plan. What is left over is missing work or extra work.

Tidying that is not needed for the feature goes on a separate list.

Done when the first task could be started right now, and the list stays useful even if the work stops after any task.
