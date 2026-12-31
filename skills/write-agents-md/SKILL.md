---
name: write-agents-md
description: Writes or trims an AGENTS.md or CLAUDE.md so that every line changes what a coding agent does, with commands that were really run. Use it when you create, clean up or review such a file, or when an agent keeps making the same mistake in a repository.
license: MIT
metadata:
  version: "1.0"
---

# Write an AGENTS.md

This file is read at the start of every task, so each line costs every time. In one study, files written by an agent made tasks about a fifth more expensive and not more successful. Agents do follow them, though, so a wrong line does harm.

1. **Look at what is there:** `AGENTS.md`, `CLAUDE.md`, the same in subfolders, and what they import. The nearest file wins for most agents. Claude Code reads only `CLAUDE.md` when both exist, unless that file contains the line `@AGENTS.md`. Keep one source and import it.
2. **Collect from evidence, not from the folder list.** Good sources: repeated review comments, commits that undo something, what CI runs, and mistakes the person had to correct. Ask the person what new people always get wrong.
3. **Run every command before you write it down.** Note what it needs, how long it takes, and how to run a single test. Do not run one that deploys, publishes or deletes just to test it; mark it as not checked.
4. **Keep a line only if it passes all three:**
   - the agent would do it wrong without this line;
   - it is not visible in the code, the configuration or the README;
   - it stays true next month.

   What usually passes: which of two similar tools to use, folders that are generated, a rule that breaks what is common elsewhere, steps that need permission. What usually fails: an overview of the folders, the list of libraries, "write clean code", style rules a formatter applies.
5. **Write rules that can be followed:** what to do, where, and the reason in a few words. "Do not edit `src/api/generated/`; run `make api` instead" is better than "be careful with generated code". Remove contradictions.
6. **Do not rely on it for safety.** It is text, not a lock. What has to be impossible belongs in permissions, a hook, a linter or CI.
7. **Move out what is needed only sometimes.** A rule for one folder goes into a file in that folder. A long procedure becomes a skill.
8. **Try it.** Take two or three real tasks, run each in a fresh session with and without the file, and compare result and effort. Remove what made no difference.

Most repositories need fewer than 60 lines. Never put a secret, a private address or a customer's name in it.

When you trim a file that people wrote, show which lines go and why before you remove them. Some record an old accident.

Done when each command has been run or marked, each line has a reason you can name, and the file is shorter than you first wanted.
