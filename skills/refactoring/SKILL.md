---
name: refactoring
description: Changes the shape of code without changing what it does, in small steps that each pass the tests. Use it when code has to be made simpler before or after a feature.
license: MIT
metadata:
  version: "1.0"
---

# Refactoring

1. **Say what gets better.** Name the one thing that is hard now and will be easy after. If you cannot, do not start.
2. **Hold the behaviour.** Run the tests. Where the code has none, write tests of what it does today, also of what looks wrong. Fix errors in a separate commit.
3. **Take small steps.** Rename, move, take out, put back in: one at a time. Run the tests after each and commit when they pass. When a step fails, take it back and make a smaller one.
4. **Remove before you add.** Dead code, a parameter that is always the same, a layer that only passes on. Search for every use before you delete.
5. **Join only what is the same.** Two pieces that look alike but change for different reasons stay apart.
6. **Stop when it is done.** Leave the rest of the file as it is and write down what you saw.

Public interfaces, stored data and messages to other programs keep their form. Changing those is not refactoring.
