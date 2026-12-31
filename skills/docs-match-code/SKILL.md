---
name: docs-match-code
description: Finds comments, README text, examples, help output and sample configuration that a change has made untrue, then corrects or deletes them. Use it when you renamed something, changed a default, a limit or a behaviour, when you draw or change a diagram, or before you commit a finished change.
license: MIT
metadata:
  version: "1.1"
---

# Docs match code

A wrong comment is worse than none, because the next reader builds on it. After a change you see the lines you edited. The sentence that became untrue is usually somewhere else.

1. **List what changed as seen from outside:** names, flags, defaults, units, limits, order, error text, files written, and things that now exist or no longer do.
2. **Search for the old words**, not the new ones, in the whole repository:
   ```sh
   git grep -n -i -E --untracked 'max.?retries|retry.?limit|three times'
   ```
   One pattern has to catch `maxRetries`, `max_retries` and `MAX_RETRIES`. Search for old numbers with their unit as well. Places that get forgotten: `.env.example`, `--help` text, the API description file, CI comments, test names, translations, screenshots.
3. **Reread the comments near the change that you did not edit:** the function's header, the file's header, the caller. Words that go stale first are *only*, *all*, *never*, *first*, *the two*, *same as*, *for now*, *not yet*.
4. **Check that claims are wired.** "The server calls this at start" needs a caller outside the tests. If there is none, write what is true today, or finish the wiring.
5. **Correct or delete:**
   - a comment that repeats the code: delete it;
   - a comment that gives a reason: update the reason;
   - a page about something that is gone: delete it, with the links to it;
   - a changelog or a dated decision: leave the text, and add a note that says what replaced it.
   When you reword a text, keep its facts, numbers, conditions and doubts. "May take up to an hour" must not become "takes an hour".
6. **Run every example you touched**, copied character by character from the page into an empty folder. Compare each flag with the program's own `--help`. Start the program with the sample configuration.

Before you draw or change a diagram, read `references/diagrams.md`.

Examples that look tested and are not:

- Go: an `Example` function without an `// Output:` comment is compiled but never run.
- Rust: a doc block marked `ignore` is not compiled, and `no_run` is compiled but not run.
- Python: `python -m doctest README.md` runs the `>>>` examples in a plain text file. The closing fence right after an expected result is read as part of it, so leave an empty line before it.

Keep documents in the same commit as the code. Do not add pages that nobody asked for.

Done when a search for each old name finds only history, and every example you touched was run and gave the output that the page shows.
