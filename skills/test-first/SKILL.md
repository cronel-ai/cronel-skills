---
name: test-first
description: Builds a feature or a fix from a failing test, one behaviour at a time. Use it when the acceptance criteria can be shown by tests.
license: MIT
metadata:
  version: "1.1"
---

# Test first

1. **List the behaviours.** Turn each acceptance criterion into one or more sentences of the form: given this, when that, then this. Add the errors and the edges the criteria leave out. For a bug, the first sentence is the case that was reported.
2. **Write one test.** Take the simplest sentence. Test through the interface a user or a caller has, not the inner parts. Name the test after the behaviour.
3. **See it fail** for the reason you expect. A test that passes at once tests nothing new.
4. **Write the least code that passes it.** Run all tests of the part you touch.
5. **Clean up** while the tests pass: names, repeats, code no test needs.
6. **Take the next sentence.** Do not write all tests in advance: the first ones change what you know.
7. **At the end, run the whole suite,** not only your own tests. What you broke is often in a part you did not look at. If it takes too long here, say which tests did not run.

A good test is independent of the others, of their order, of the clock and of the network. Use the real parts where they are quick, and a simple stand-in where they are not. Do not test that a stand-in was called when you can test what came out.

When a test is hard to write, the interface is usually wrong. Change it now, while it is cheap.
