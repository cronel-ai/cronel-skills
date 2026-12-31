---
name: code-review
description: Reviews a change for errors that matter and reports each with its place and proof. Use it to review a branch or to check your own change before you hand it over.
license: MIT
metadata:
  version: "1.1"
---

# Code review

Look for what would hurt a user or the next person who changes the code. Style is the formatter's work.

Before you review work that you made yourself, read `references/second-reader.md`.

1. Read what the change is for, then the whole diff once, without writing anything. `git diff --merge-base origin/main` shows the commits and the uncommitted work, measured from where the branch left `origin/main`. It leaves out new files: `git ls-files --others --exclude-standard` lists them. `gh pr diff 123` shows a pull request without checking it out.
   Do not switch, stash or reset anything in the person's folder. In somebody else's change, repair nothing unless you were asked to.
2. Go through it again with these questions:
   - Does it do everything that was asked, and nothing else?
   - What input, order or state makes it wrong? Try empty, one, many, very large, twice and at the same time.
   - What happens when a call in it fails half way?
   - Who may call it, and what may they see?
   - Which callers of the changed code did the change not touch? Search for them.
   - Which test would fail if the change were taken back? If none does, it is not tested.
3. Prove each finding before you report it. Look first whether a caller or an earlier check rules it out. Then name the input and the wrong result, or write the failing test. Drop what you cannot show.
4. Report each one with file and line, what happens, and how much it matters. Put the ones that block first. Keep errors that were there before the change apart. Say so plainly when there is nothing, and name the files you did not read.
