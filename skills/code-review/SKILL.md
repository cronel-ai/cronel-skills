---
name: code-review
description: Reviews a change for errors that matter and reports each with its place and proof. Use it to review a branch or to check your own change before you hand it over.
license: MIT
metadata:
  version: "1.0"
---

# Code review

Look for what would hurt a user or the next person who changes the code. Style is the formatter's work.

1. Read what the change is for, then the whole diff once, without writing anything.
2. Go through it again with these questions:
   - What input, order or state makes it wrong? Try empty, one, many, very large, twice and at the same time.
   - What happens when a call in it fails half way?
   - Who may call it, and what may they see?
   - Which callers of the changed code did the change not touch? Search for them.
   - Which test would fail if the change were taken back? If none does, it is not tested.
3. Prove each finding before you report it: name the input and the wrong result, or write the failing test. Drop what you cannot show.
4. Report each one with file and line, what happens, and how much it matters. Put the ones that block first. Say so plainly when there is nothing.
