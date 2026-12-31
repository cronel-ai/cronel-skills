---
name: performance-investigation
description: Makes slow code faster by measuring first and changing one thing at a time. Use it when something is too slow, uses too much memory or has to meet a limit.
license: MIT
metadata:
  version: "1.0"
---

# Performance investigation

1. **Set the goal.** Write down what is slow, for how much data, and how fast it has to be. Without a goal there is no end.
2. **Measure.** Build a run you can repeat with data of the real size. Run it at least five times and note the median and the spread. A release build, not a debug one.
3. **Find where the time goes.** Use the profiler of the language. Do not guess: the slow place is seldom the one it looks like.
4. **Look for the usual causes first.** Work done again in a loop; one query for each row; a missing index; reading everything to use a little; waiting one after another for things that could wait together; copying large data.
5. **Change one thing.** Measure again in the same way. Keep the change only if it is clearly better than the spread. Take it back if not.
6. **Stop at the goal.** Simple code that is fast enough is better than clever code that is faster.
7. **Keep it.** Add a test or a check that fails when it becomes slow again, with room for a slower machine.

Report the numbers before and after, the data and the machine.
