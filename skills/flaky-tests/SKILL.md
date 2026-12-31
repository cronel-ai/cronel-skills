---
name: flaky-tests
description: Finds out why a test passes sometimes and fails at other times, and removes the cause instead of hiding it with a retry. Use it when a test fails at random, only on CI, only together with other tests, or passes when you run it again.
license: MIT
metadata:
  version: "1.0"
---

# Flaky tests

A test that fails sometimes has a cause every time. It is in the test, or it is a real bug that users meet too.

1. **Count before you change anything.** Run the test alone many times and write down failures out of runs. If it never fails alone, run it with its neighbours, in parallel, in random order, with as many workers as CI has. Take the command from `references/commands.md`.
2. **Keep one failing run:** the seed, the order, the worker, the time of day, the log, the trace. The first line that differs from a passing run is your lead.
3. **Let the pattern point to the cause:**

   | It fails | Look for |
   |---|---|
   | only with other tests | shared rows, files, settings, module state. Halve the list of tests until two are left |
   | only when alone | something an earlier test left behind |
   | only in parallel | the same port, account, file or table |
   | at some hours, or at the end of a month | "today", time zones, a fixed date that has passed |
   | on slow machines | fixed waits, a missing `await`, animation, a time limit that is too tight |
   | with the same rows in another order | a query without `order by`, a set or map |
   | at a steady rate everywhere | random input, or a real race in the product |

4. **Make it fail every time.** Change one thing: delay that response, set the clock to 23:59:59, run the two tests in the bad order. Until you can switch the failure on and off, you have a guess.
5. **Ask whether the product is wrong.** If a user could meet the same order of events, repair the product and keep the forced failure as a test.
6. **Remove the cause:** wait for a condition, give the test its own data, pass the clock in, sort.
7. **Count again, enough times.** A test that fails 1 time in 20 still gets through 20 runs in a row more than one time in three. Without a forced failure, you need about three times as many clean runs as the old rate: 60 for 1 in 20, 300 for 1 in 100.

Do not add a retry, a longer limit, a skip or a sleep and call it fixed. Where the project already retries, "passed on the second try" is a failure to look into.

**Stop and ask** when the test blocks others and the cause will take long. Offer to set it aside, with an owner and an end date, in a job that still runs and reports it.

Done when you can name the cause in one sentence, and show the count before and after with the same command.
