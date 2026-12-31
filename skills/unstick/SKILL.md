---
name: unstick
description: Notices that work is going round in circles and changes the approach, or stops with a useful note. Use it when the same error comes back after two attempts, a fix breaks something else, you are about to try "one more thing", or a task takes far longer than it should.
license: MIT
metadata:
  version: "1.0"
---

# Get unstuck

Trying harder in the same direction feels like progress. The sign that it is not: you can no longer say what the last attempt taught you.

1. **Stop editing.** Write down what you wanted, what happens (the exact message), and each attempt with its result, one line each. If you cannot remember an attempt, look at the history.
2. **Go back to the last state that worked,** and keep your attempts on a branch. Fixes piled on top of each other hide which one mattered. Check first that the working state still works. If it does not, the cause is outside your change.
3. **Question what you took for granted.** Test each with one command:
   - Is the file I edit the one that runs? Put an obvious error into it.
   - Is it the version, the branch, the environment, the folder I think it is?
   - Is something old being used: a cache, a build output, a server that is still running?
   - Does the test itself work? Does the documentation describe this version?
   - Is the message about the first thing that went wrong, or the last?
4. **Change the kind of attempt,** not the details:
   - make it smaller: the shortest program that still shows it;
   - halve it: remove half and see on which side the problem is;
   - compare: find a place where the same thing works, and list the differences;
   - read the source of the thing that complains, at the line that complains;
   - go round it: another way to reach the goal that does not need this at all.
5. **Set an end.** Two more attempts, of a different kind. Then stop.
6. **Ask well.** What you wanted, what happens, what you have ruled out and how, your best guess, and the one thing that would help. This is a good result. A pile of guesses in the code is not.

Do not get past an obstacle by switching off the test, catching and dropping the error, raising a limit, or deleting the check. That is still being stuck, only quieter.
