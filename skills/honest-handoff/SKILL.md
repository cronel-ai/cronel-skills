---
name: honest-handoff
description: Writes the report or note at the end of work, so that the next person knows what is finished, what is not, what was not tried and what could go wrong. Use it when you finish or stop a task, hand it to someone else, or are asked for a summary or a status.
license: MIT
metadata:
  version: "1.1"
---

# Honest handoff

The reader decides what to do next from your words alone. The most expensive sentence is one that sounds finished and is not.

1. **Start with the state in one sentence:** finished, finished with an exception, or not finished. If something is broken, that is the first sentence.
2. **Say what is different now,** from the point of view of the person who uses it. Not a list of files; the diff shows those.
3. **Say how you know.** The check you ran, as a command that can be repeated, the commit it ran on, and what it showed. Keep "tested", "it compiles" and "I believe" apart.
4. **Say what is missing:** parts of the request you did not do, cases you did not try, shortcuts you took, things you switched off or left behind (a flag, test data, a running process).
5. **Say what surprised you,** and what you decided on your own: an assumption, a different way than asked, a new package. The reader should not have to discover it.
6. **End with what has to happen next,** and who does it. If you need a decision, ask one clear question and say what you suggest. If somebody is to continue the work, give the command that shows the present state, and mark which of your explanations are only guesses.

Then read it again as somebody who was not there:

- Does every "done" have a check behind it?
- Would they be surprised by anything in the code that is not written here?
- Can the first two sentences stand alone? Many read no further.
- Is there anything that only makes sense if you know how the work went? Cut the story of your attempts, except for a dead end that the next person would walk into as well.

Keep it short. Five true lines are better than a page. Do not soften a failure with "mostly" or "should", and do not list small successes in front of a large open problem.
