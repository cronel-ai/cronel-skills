---
name: write-a-skill
description: Writes an agent skill that changes what the agent does, and shows it by comparing runs with and without the skill. Use it when you create, improve or review a SKILL.md, or when someone wants to teach an agent a procedure they keep explaining.
license: MIT
metadata:
  version: "1.1"
---

# Write a skill

In one study, 92 of 98 public skills had no measurable effect. The useful ones held a step that agents leave out.

1. **See the failure first.** Take two or three real requests and run them without a skill, each in a fresh session. Write down what went wrong or was missing. If nothing did, no skill is needed; say so.
2. **Choose the form:**

   | What you have | Where it belongs |
   |---|---|
   | A rule a machine can check | A linter, a test or CI |
   | The same steps with no judgement | A script |
   | A short fact or a habit for every task | `AGENTS.md`. A skill has to be opened first |
   | Something that has to be impossible | A permission or a hook |
   | A procedure with judgement, needed sometimes | A skill |

3. **Name it so that the name alone explains it.** Some agents show only the name at first: `database-migration`, not `db-helper`. Then write the description: one sentence on what it does, one on when to use it, in words people really type.
4. **Write only what closes the gap from step 1.** Numbered steps, in order, each saying how. Name the traps, and show a wrong line next to the right one. Delete what any textbook says. Do not add a template to be filled in: agents then serve the template and forget the task.
5. **Move rare detail to `references/`,** and send the agent there with a condition: "Before you add a package, read …". A plain mention stayed closed in our tests.
6. **Check facts at the source.** Name the version, tell the agent to look at the installed one, and leave out what you cannot confirm.
7. **Make it safe to load.** No command that downloads and runs something, no secrets. Before a step that deletes or publishes, the skill looks and asks. If only a person should start it, look for a setting such as `disable-model-invocation: true` in Claude Code.
8. **Measure.** The requests from step 1, with and without the skill, several runs each, judged by something you can check: a test, a file, a number. Keep one request back that you did not use while writing.
9. **Test the opening.** Collect requests that should open it and near ones that should not. Run each about three times. If it opens too rarely, add the missing situation to the description.

Keep the body under 450 words. Some agents cut loaded skills short in long sessions, so the main point comes first.

Done when the runs with the skill are better in a way you can show. If not, cut parts or drop the skill, and say so.
