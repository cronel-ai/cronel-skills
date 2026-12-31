# A second reader

For work you made yourself. You know what the code is meant to do, so you read what you meant and not what is there.

Keep the expectation modest. In one study a second look did better in a fresh session than in the same one. Compared with a single look by the maker, the gain was not certain. So look yourself first, and add a reader where a mistake is expensive: money, permissions, stored data, a public interface, or a change too large to keep in your head. A small change does not need one.

## How

1. **Review it yourself first** with the steps in `SKILL.md`, and repair what you find. A reader should not spend time on what you could have seen.
2. **Hold the version still.** Note `git rev-parse HEAD` and `git status --short`, and do not edit while somebody reads. Otherwise the findings describe code that no longer exists.
3. **Take a reader who does not have this conversation:** a new session, or a helper that starts empty. A helper that takes over your conversation takes over your reasons as well, and is not a second reader.
4. **Give them only this:**
   - the request, in the person's own words;
   - the project's rules, and decisions the person made, marked as decided;
   - where the change is, and the commit it starts from;
   - how to run the tests.
5. **Do not give them** your explanation, your doubts, what you already found, or "do not report X". A reader who was told what to leave out leaves out real errors too.
6. **Let them read and run, not change.** No edits, commits, `git checkout`, `stash` or `reset`. They work in your folder, and one of these can cost you uncommitted work.

A brief that works:

> Find what is wrong with this change. You are seeing it for the first time. Request: "…". Rules: `AGENTS.md`. Diff: `git diff a1b2c3d`, plus the new files from `git ls-files --others --exclude-standard`. Tests: `npm test`. For each finding give file and line, the input that triggers it, what goes wrong, and how you know: seen in a run, or only read. Change nothing. "Nothing found" is a good answer.

## What to do with the findings

Somebody who is asked to find errors will find some, even in good code. Treat each one as a claim:

| What you see when you try it | What to do |
|---|---|
| It happens | Repair it, with a test |
| It does not happen, and you can show that | Drop it, and keep the proof for the report |
| It happens, but it did before your change as well | Do not repair it here. List it |
| It is a matter for the person: what the feature should do | Ask, with your suggestion |
| You can neither show nor refute it | List it as not confirmed. It is your own work, so do not drop it quietly |

## When to stop

Stop at the first of these:

- a round brings no finding that is both confirmed and important. Remarks about style or names do not start another round;
- three rounds are over. Tell the person what is still open and let them decide;
- your repairs cause the next findings in the same place for the second time. The approach is wrong there. Think again instead of patching.

Look again after a repair only when it changed what the code does, and use a new reader. The earlier one already has an opinion.

Do not reach the end by making the question easier.

## When you have no second reader

Do not play both parts in one conversation and call it independent. Do your own review, and write in the report: "Not read by anybody else." If the change is in the expensive group above, give the person the brief, so that they can start a new session with it.

In the report, name the commit that was read, how many rounds there were, what was confirmed, what was dropped and why.
