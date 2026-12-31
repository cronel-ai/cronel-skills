---
name: debugging
description: Finds the real cause of an error by guessing, adding traces and making it happen again before fixing it. Use it for an error whose cause is not clear at first sight, or a test that fails now and then.
license: MIT
metadata:
  version: "1.1"
---

# Debugging

Do not change the code until you can make the error happen.

1. **Make it happen.** Write the smallest test or command that shows it. It has to be the error the person described, not another one near it. For one that comes and goes, run it many times and note how often it fails.
2. **Read what it says.** The whole message, the first error rather than the last, and the code at the place it names.
3. **Guess.** Write down two to four causes that would explain everything you saw. For each, say what you would see if it were true.
4. **Trace.** Add the few log lines that tell the causes apart, all with the same mark, such as `DBG7`. Change one thing at a time. Run it again. Cross out the causes the output rules out. If none is left, go back to step 3 with what you learned.
5. **Look for what changed.** When it worked before, search the history between the good and the bad version by halves. Before you start, read `references/find-the-commit.md`: a check that is not there in old versions points to the wrong commit.
6. **Fix the cause.** Not the place where it shows. Making a wait longer or trying again hides an error; it does not fix it.
7. **Prove it.** The test from step 1 fails without the fix and passes with it. Look for the same mistake elsewhere. Take your log lines out; search for the mark.

After three guesses that were all wrong, stop. Write down what you know and ask.

If the person only asked why it happens, report the cause and leave the code as it is.
