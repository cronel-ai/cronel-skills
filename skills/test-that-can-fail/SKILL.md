---
name: test-that-can-fail
description: Shows that a test really catches the mistake it is meant for, by breaking the code on purpose and watching the test fail. Use it when you have written or changed tests, when tests pass at the first try, or when bugs get through although everything is green.
license: MIT
metadata:
  version: "1.0"
---

# A test that can fail

A test that passes tells you nothing until you have seen it fail for the right reason. Tests written after the code often repeat what the code does instead of what it should do.

1. **Break the code, not the test.** For each new test, make one small change to the code it covers: turn a condition round, leave out a line, return a fixed value, move a limit by one. Run the test.
   - It fails with a message that names the problem: good.
   - It passes: it does not test that. Repair it.
   - It fails for another reason (a missing file, a time-out): it would hide the real mistake. Repair it.
2. **Put the code back,** and check with `git diff` that nothing of the damage is left. Run the test again.
3. **For a bug fix,** take the fix out and run the new test. It has to fail in the way the person reported.

Look for these in particular, because they are always green:

- no assertion, or one inside a callback, a loop or a `catch` that never runs;
- an asynchronous check that nobody waits for;
- a mock that returns the very value which is then checked, or a replacement for the thing being tested;
- an expected value that is computed with the same code or copied from its output;
- `is not null`, `was called` or a stored snapshot nobody read, where the exact result matters;
- a filter, a skip mark or a file name because of which the test never starts. Check that the number of tests went up.

4. **Test the promise, not the way there.** If a change that keeps the behaviour breaks the test, it is tied to the inside. Go through the public entry point.
5. **Choose the breaks that hurt:** permissions, money, limits, the error path, two at the same time. You do not have to do it for every line. When a mutation testing tool is already set up, let it do this on the files you changed.

Do not weaken a test so that it passes. If you think the test is wrong, say why, and what the right expectation is.

Report which damage each test caught. Say openly which behaviour still has no test that could fail.
