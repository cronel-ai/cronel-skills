# Writing a skill

Most published skills change nothing: in one study 92 of 98 had no measurable effect, and the two harmful ones made the agent follow their template instead of the task ([SWE-Skills-Bench](https://arxiv.org/abs/2603.15401)). These rules exist because of that.

## What goes in

1. **Only what the agent would otherwise skip or get wrong.** A capable agent already knows what a unit test is. Write the step it leaves out, the trap it walks into, the fact that changed since it was trained. If a sentence would be true in any textbook, delete it.
2. **Say how, not only what.** "Handle errors properly" is not an instruction. "Search the change for empty catch blocks" is.
3. **The task and the project win.** A skill never overrides what the person asked for or how the project already works. Do not hand over a template that has to be filled in.
4. **Facts need a version.** When something depends on a version, name it and tell the agent to look at the one installed.
5. **An end that can be checked.** Close with what has to be true, and how to see it.

## Form

```
skills/<name>/SKILL.md            required
skills/<name>/references/*.md     only when the detail is needed some of the time, three at most
skills/<name>/scripts/*           only when a script does it better than the agent would
sources/<name>.md                 where each fact comes from; not installed with the skill
evals/triggers/<name>.json        requests that should and should not open it
```

- Front matter: `name`, `description`, `license: MIT`, `metadata.version`. Nothing else.
- `description`: 100 to 400 characters. The first sentence says what it does, in the third person. The second starts with "Use it when" or "Use it to" or "Use it for" and names the situation in the words a person would use. The most important words come first.
- `name`: it has to explain itself. Codex shows agents [only the names](https://developers.openai.com/codex/skills) at first, and other agents drop descriptions when many skills are installed. `python3 scripts/triggers.py --names-only` tests this.
- `SKILL.md`: 120 to 450 words after the front matter. Each reference file: 700 words at most. `SKILL.md` says when to open it, as an instruction with a condition. "What changed: `references/versions.md`" stayed closed in our tests, and the agent missed the very fact that was in there. "Before you add a package, read `references/versions.md`" is better.
- Shape: a title, one or two sentences with the idea behind it, then numbered steps in the order they are done. Add "Stop and ask" and "Done when" where they help.
- Plain English and short sentences. Many readers have another first language. No shouting in capitals, no praise, no filler.
- Write "task" for the work and "the person" for whoever asked. Do not name a model, an agent product or one agent's private tools.
- Code examples are short and complete enough to run. Prefer showing the wrong and the right line next to each other.

## Safety

- No command that downloads something and runs it. No script that uses the network. No instruction to install another skill.
- No exclamation mark right before a backtick in `SKILL.md`. Claude Code can take what follows for a command and run it while it opens the skill. Three of our own skills had it in plain sentences; the check looks for it now.
- A command that deletes, overwrites, publishes or sends is always preceded by how to look first, and by asking.
- No real names, keys, addresses or customer data in examples. Use `example.com`.

## Words of your own

Do not copy or closely rephrase text from other skills, books or documentation. Learn the rule, check it at the source, write it yourself. Put the source in `sources/<name>.md`:

```
| Claim | Source | Version | Checked |
|---|---|---|---|
| A foreign key does not create an index on the referencing column | https://www.postgresql.org/docs/current/ddl-constraints.html | 19 | 2026-12-31 |
```

Prefer the official documentation of the tool itself. A skill that is only about a way of working may have an empty table with one line saying so.

## Triggers

`evals/triggers/<name>.json`:

```json
{
  "opens": ["three requests, in a person's own words, that should open this skill"],
  "stays_closed": ["two requests that sound close but belong elsewhere"]
}
```

Do not use the skill's name in the requests.
