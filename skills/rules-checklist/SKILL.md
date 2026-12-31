---
name: rules-checklist
description: Collects the rules a piece of work has to follow, from the request and the project's own guides, and checks the result against each of them at the end. Use it when a project has a guide or conventions, when the person sets conditions such as "do not touch" or "only use", or when work runs long.
license: MIT
metadata:
  version: "1.0"
---

# Rules checklist

A rule read at the start is easily lost by the end of long work. Breaking a stated rule is the most common reason why developers correct an agent. Write the rules down where you will see them again.

1. **Collect.** Read, in this order: the request and the whole conversation; `AGENTS.md`, `CLAUDE.md` or a similar guide in the root and in every folder you will touch; `CONTRIBUTING`; the settings of the formatter, the linter and the checks that run before a commit.
2. **Write a list** of the rules that apply to this task, one line each, in words that can be answered with yes or no. Keep limits in the person's own words: "do not add a package", "keep the old address working".
   Leave out what a tool checks by itself. Write down the command of that tool instead.
3. **Look for conflicts now.** What the person said last wins over what they said earlier, and both win over the guide. A guide in a deeper folder wins over the one above it. If a rule makes the task impossible, stop and ask. Do not bend it quietly.
4. **Look at the list again** before you add a dependency, change a public interface, create a file in a new place, or move on to the next part. If the conversation was shortened or you start again, rebuild the list from the sources, not from memory.
5. **Check at the end.** Read your whole diff, line by line, against each rule. For every rule write *kept* with the place that shows it, or *broken* with the reason.
6. **Repair or report.** Repair what you broke. If a rule had to be broken, say so in the first lines of your report.

When the person corrects you during the work, that is a new rule. Add it to the list, and look for the same mistake in what you have already done.

Done when every rule on the list has an answer that you checked in the diff.
