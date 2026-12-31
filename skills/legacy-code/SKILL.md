---
name: legacy-code
description: Changes old code that has no tests by first recording what it does today, then finding a safe place to cut in and moving in small steps. Use it when you must fix or extend code that nobody dares to touch, that has no tests, or whose author is gone.
license: MIT
metadata:
  version: "1.0"
---

# Legacy code

Without tests, the running behaviour is the only specification. Write it down before you change it, including the parts that look wrong.

1. **Find the one place that has to change**, and everything that reaches it: callers, scheduled jobs, files and reports that read its output. `git blame -w -C -C -C path` looks through reformatting and moved code to the commit that really wrote a line.
2. **Record what it does today.** Call it with real inputs (from logs or fixtures, with personal data removed), look at the result and paste that into the test. Do not write what you think it should return.
   ```python
   # Recorded from the running code, not from a specification.
   TODAY = [("12,50", 1250), ("", 0), ("abc", 0), ("-3", 300)]  # "-3" looks wrong: ask

   def test_parse_amount_as_today():
       assert [(text, parse_amount(text)) for text, _ in TODAY] == TODAY
   ```
   Fix the clock, random numbers, sort order and locale first, or the record changes on every run. Cover the branches you will touch, plus empty, null, negative and very large.
3. **Check that the record holds.** Break the line you are going to change. If no test fails, you have not recorded it yet.
4. **Find the smallest opening.** In this order:
   - pass the dependency in as a parameter, with today's one as the default;
   - pull the calculation out of the reading and writing around it;
   - if nothing inside can be reached, test the whole program from outside, by its output or its files.
   Until the record exists, only move code. Change no logic.
5. **Move, then change, in separate commits.** Put new logic into a new, tested function and call it from the old one, instead of adding a branch to 600 lines. Do not reformat the file; it hides your change and spoils the history.
6. **Keep odd behaviour until you know who relies on it.** Search for its consumers: exports, saved data, other programs, people who built a habit on it. Keep it, mark it with a comment and tell the person. Do not repair it on the way.
7. **For a risky rewrite, run both.** Return the old result, compute the new one beside it, and log the differences. Only do this when running twice has no side effect.

Stop and ask when you cannot run the code at all, when the recorded behaviour loses money or shows data to the wrong person, or when the step needs production data.

Done when the recorded tests passed before your change and pass after it, except those you changed on purpose. Name these, with the old and the new result.
