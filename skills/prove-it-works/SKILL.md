---
name: prove-it-works
description: Checks finished work by running it and showing what came out, and says plainly what was not checked. Use it before you say that something is done, fixed, passing or ready.
license: MIT
metadata:
  version: "1.0"
---

# Prove it works

"It should work now" is a guess. Before you write *done*, *fixed* or *passing*, run the thing and read the result.

1. **List the claims.** Write down each thing you are about to say is true: the bug is gone, the tests pass, the page loads. Take them from the request, not from your diff.
2. **Pick the check that could prove you wrong.** For each claim, the most direct one:
   - a bug: the steps that showed it, before and after the fix;
   - a screen: open it and look, with real content in it;
   - a command or an endpoint: call it the way its user would, once with bad input;
   - a build or a script: run it from a clean state, not on top of old output.
   A type check or a build proves that the code compiles. It does not prove that it does the right thing.
3. **Run it now.** A run from before your last edit no longer counts. Run the whole check, not only the part you expect to pass.
4. **Read all of the output.** Look at the exit code, the number of tests that ran, and skipped tests and warnings. "0 failed" out of 0 tests is a failure to run.
5. **Report in three parts:**
   - *Checked:* the claim, the command, the line of output that shows it.
   - *Not checked:* what you could not run, and why. Name the step the person has to do.
   - *Still wrong:* anything that failed, with its output, even when you think it was failing before you came.

If a check fails, the work is not done. Fix it or say so in the first sentence. Do not change the check so that it passes.

When you find that something you said earlier was wrong, correct it openly.
