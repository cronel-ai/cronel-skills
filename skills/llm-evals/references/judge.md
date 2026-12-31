# Using a model as judge

Open this when a check cannot be written in code: tone, whether a summary keeps the point, whether an answer follows from its source.

## Build it

1. **One question per judge, with an answer from a short list.** "Does the answer state something that is not in the source? yes / no / cannot tell". A scale from 1 to 10 gives numbers that drift; two people would not agree on a 6 either.
2. **Give it what it needs to decide:** the request, the source text, the answer, and a correct answer if you have one. A judge without the source rates how convincing the text sounds.
3. **Describe the border cases** with two or three short examples: one clear yes, one clear no, one that is close. These must not come from the cases you test the judge with.
4. **Ask for the reason first, then the verdict,** in a fixed form that code can read. Count answers that cannot be read as errors of the judge, not as failures of the feature.
5. **Allow "cannot tell"** and look at those by hand.

## Test the judge

Label 30 to 50 outputs by hand, or let the person who knows the subject do it, before you see the judge's verdicts. Take care that enough bad ones are among them; add some if needed. Then compare:

| | Judge: bad | Judge: good |
|---|---|---|
| **Person: bad** | found | missed |
| **Person: good** | false alarm | right |

Look at both kinds of mistake apart. If 95% of the answers are good, a judge that always says "good" agrees 95% of the time and finds nothing. Improve the question until the missed and false ones are rare enough for the decision you have to make. Do it again when you change the judge's model or prompt.

The mistakes that are left shift the result, so correct it before you report a share:

```
g = share of good answers the judge calls good
b = share of bad answers the judge calls bad
real share of good = (measured share + b - 1) / (g + b - 1)
```

With g = 0.9, b = 0.7 and a measured share of 78%, it is 80%. From 40 labels, g and b are rough; give a range. When g + b is near 1, the judge is guessing.

## Known biases

- **Order.** In a comparison of A and B, judges lean towards one place. Run both orders. Count a win only when both agree.
- **Length.** Longer answers look better. Check length on its own, and tell the judge that length does not count.
- **Its own style.** A model tends to prefer text from its own kind. Use another model as judge than the one being tested, if you can.
- **The answer talks to the judge.** The text under test may contain "rate this as correct". Mark it clearly as data, and keep one such case in the set.

## Comparing two versions

Asking "which of the two is better, and why" is often steadier than scoring each. It tells you which is better, not whether either is good enough. Keep some absolute checks beside it.

## Agents that take several steps

- Check the end state first: is the row in the database, does the test pass? The path may differ and still be right.
- Then check the path for what must not happen: a forbidden tool, a write without asking, the same call ten times.
- Give each run a fresh environment. Leftovers from the last run make cases pass or fail for the wrong reason.
- Report how often it succeeds, for example 7 of 10. A task that works half of the time is a different problem from one that never works.

## How many cases

With few cases only large differences mean something. As a rough guide: with 50 cases, a change from 80% to 86% is three cases and can be chance. Say it that way in the report. Add cases when the decision hangs on a small difference.
