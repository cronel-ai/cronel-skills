---
name: simplify-code
description: Removes needless layers, options nobody asked for, copied helpers and checks for things that cannot happen, and keeps the behaviour the same. Use it when code feels over-built or hard to follow, or right after a first version works.
license: MIT
metadata:
  version: "1.0"
---

# Simplify code

Doubt the code you just wrote before you doubt anyone else's. A fresh solution usually carries an option, a wrapper or a fallback that nobody asked for. Taking those out helps more than renaming.

1. **Set the edge.** Stay inside the current change unless the person named more. Run the tests before the first edit. If nothing tests this code, use the `legacy-code` skill first.
2. **Ask each part who needs it.** Search for the callers, then decide:

   | What you find | What to do |
   |---|---|
   | A parameter that every caller fills with the same value | Move the value inside |
   | An interface or base class with one implementation | Use the class itself |
   | A function that only passes its arguments on | Call the inner one |
   | A setting, flag or hook that was not requested | Remove it, with its tests and documents |
   | A helper the project already has | Use the old one. Search for what it does ("slug", "retry"), not for your name for it |
   | A helper the language has by now | See `references/built-ins.md` |
   | A check for a state that the type or the only caller rules out | Remove it. Keep checks where data comes in from outside |

3. **Read the odd line before you cut it.** `git log -S'the odd text' -- path/to/file` finds the commit that brought it. If it came with a bug fix, keep it and write the reason next to it.
4. **Leave look-alikes apart.** Two blocks with the same text but different reasons to change are not duplicates. If the merged function needs a flag to know who is calling, undo the merge.
5. **Keep the corners.** These look like tidying and change behaviour:
   - `a || b` to `a ?? b`: `0`, `""` and `false` now pass through;
   - a loop to `Promise.all`: the order and the load change;
   - a list to a generator: errors come later, and it can be read only once;
   - joining two `if`s: a side effect in the second one may be skipped.
6. **Stop** when a step only moves code, or when a reader has to open more files than before. Fewer lines is not the goal; a nested one-line condition is shorter and worse.

Stop and ask when something looks useless but can be reached from outside the repository, such as a public function, a command-line option or a field in a response.

Done when:

- the same tests pass, and you did not edit what they expect;
- behaviour changes, if any were needed, are in a separate commit;
- you can say for each removed part that you looked for its users and found none.
