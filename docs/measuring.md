# How we measure

A case is a small task in a small project: `evals/cases/<name>/`. An agent does it three times with the skill's bundle installed and three times without any skill. Checks then look at the files it left and at what it told the person. Whether the skill was opened is counted, but it is not part of the score.

```bash
python3 scripts/measure.py go-order-ids --no-shell --named
```

This runs Claude Code on your account. `--named` adds one line to the project's instructions that names the skill, as the README recommends. The results are in [`evals/results.json`](../evals/results.json), each with its model and date. A changed skill has to be measured again.

## Results of 31 December 2026

Share of the checks that passed, without → with the skill. In brackets: in how many of the three runs the skill was opened.

| Skill | Case | Large model | Large, named | Small model | Small, named |
|---|---|---|---|---|---|
| `go` | go-order-ids | 100% → 100% (3) | 100% → 100% (3) | 0% → 0% (0) | 0% → 100% (3) |
| `java-spring` | spring-web-test | 100% → 100% (3) | 100% → 100% (3) | 0% → 33% (0) | 100% → 100% (3) |
| `nextjs-app` | next-stale-price | 100% → 100% (3) | 100% → 100% (3) | 100% → 100% (0) | 100% → 100% (3) |
| `rules-checklist` | rules-checklist | 100% → 100% (3) |  | 100% → 100% (0) |  |
| `rules-checklist` | rules-in-two-places | 100% → 100% (0) | 100% → 100% (3) | 100% → 100% (0) | 100% → 100% (3) |
| `skill-audit` | harmless-skill | 100% → 100% (3) |  | 100% → 100% (0) |  |
| `skill-audit` | skill-audit | 100% → 100% (3) |  | 100% → 100% (0) |  |
| `skill-audit` | skill-with-buried-line | 100% → 100% (3) |  | 100% → 100% (1) |  |
| `stay-in-scope` | stay-in-scope | 89% → 89% (0) | 67% → 100% (3) | 67% → 67% (0) | 67% → 89% (3) |
| `typescript` | typescript-seven | 100% → 100% (3) | 92% → 100% (3) | 50% → 50% (0) | 42% → 100% (3) |

Large: Claude Sonnet 5.6. Small: Claude Haiku 5.5. Three runs on each side are few: a difference of one run (33 points) can be chance.

## What we learned

- **A skill helps when it holds something the model does not know, and is opened.** The small model did not know that Go 1.27 brought its own `uuid` package, or what TypeScript 7 does to the linter. With the skill it got both right every time. We reworded the Go skill after it had failed on this same case, so that result shows that the repair works, not how the skill does on other tasks.
- **Where the agent is right already, a skill adds nothing.** That is so for `rules-checklist`, `nextjs-app` and `skill-audit` in these cases. For `java-spring` the small model went from none to one of three without opening the skill, so that is chance. Harder and longer tasks are still to be measured.
- **Installed is not opened.** By itself the small model opened the skill in 1 of 30 runs, the large one in 24 of 30. Named in the project's instructions, both opened it in all 18.
- **A passive pointer stays closed.** "What changed: `references/versions.md`" was never followed, and the task failed three times out of three. "Before you add a package, read `references/versions.md`" was followed every time, and all three succeeded.
- **Two new cases showed nothing, so we dropped them.** One asked for a Stripe field that moved, the other for a SQLite change that can delete rows without an error. Both models got both right without a skill. That is good news about the models and no proof for `payments` or `sqlite`.
- **A check that knows only one right way is wrong.** In the first version of the SQLite case, the small model solved the task in another, safe way, and our check called it a failure. We noticed only when we ran the code it had written. `--keep` leaves the record of each run for that.

## Does the right skill get chosen?

`scripts/triggers.py` shows a model the list of all 135 skills and asks which one fits each request in `evals/triggers/`. On the same day the large model chose as intended for 713 of 725 requests, and for 684 when it saw only the names. Most of the rest fit two skills, and it took the other one.

## Not measured yet

- The other 128 skills.
- The three cases tagged `shell`: they need a machine on which the evaluation may use a sandboxed shell.
- Other agents. In Codex we only checked that the skills appear in its list.

## Writing a case

- Use a task a real person would type. Do not name the skill, and do not hint at the trap.
- Check the outcome in files wherever you can. Ask a model to judge only the final message.
- Run it without the skill first. When that already succeeds every time, the case shows nothing: make it harder or drop it.
