---
name: write-agents-md
description: Writes or trims an AGENTS.md or CLAUDE.md so that every line changes what a coding agent does, with commands that were really run. Use it when you create, clean up or review such a file, or when an agent keeps making the same mistake in a repository.
license: MIT
metadata:
  version: "1.1"
---

# Write an AGENTS.md

This file is read at the start of every task, so each line costs every time. In one study, files written by an agent made tasks about a fifth more expensive and not more successful. A wrong line does harm, because agents follow it.

1. **Look at what is there:** `AGENTS.md`, `CLAUDE.md`, the same in subfolders, and what they import. Many agents join these files from the top folder down, and some follow either one when two contradict each other: correct the upper rule. Claude Code reads only `CLAUDE.md` when both exist, unless it contains the line `@AGENTS.md`; a private `CLAUDE.local.md` counts too. Keep one source and import it.
2. **Collect from evidence, not from the folder list:** repeated review comments, reverted commits, what CI runs, and mistakes the person had to correct.
3. **Run every command before you write it down.** Note what it needs, how long it takes, and how to run a single test. Do not test one that deploys, publishes or deletes; mark it as not checked.
4. **Keep a line only if it passes all three:**
   - the agent would do it wrong without this line;
   - it is not visible in the code, the configuration or the README;
   - it stays true next month.

   What usually passes: which of two similar tools to use, folders that are generated, a rule that breaks what is common elsewhere, steps that need permission. What usually fails: an overview of the folders, the list of libraries, "write clean code", style rules a formatter applies.
5. **Write rules that can be followed:** what to do, where, and why. "Do not edit `src/api/generated/`; run `make api` instead" is better than "be careful with generated code". Before you add a line on the length of answers or code, read `references/every-session.md`.
6. **Do not rely on it for safety.** It is text, not a lock. What has to be impossible belongs in permissions, a hook, a linter or CI. So does a mistake that came back in spite of its rule.
7. **Move out what is needed only sometimes.** A rule for one folder goes into a file in that folder. A long procedure becomes a skill.
8. **Try it.** Run two or three real tasks in fresh sessions, with and without the file. Remove what made no difference.

Most repositories need fewer than 60 lines. Never put a secret, a private address or a customer's name in it.

When you trim a file that people wrote, show which lines go and why. Some record an old accident.

Done when each command has been run or marked, and each line has a reason you can name.
