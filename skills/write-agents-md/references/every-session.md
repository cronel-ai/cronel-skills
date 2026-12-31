# Lines for every session

Some habits are wanted in every task: short answers, and no more code than needed. A skill is the wrong place for them, because it has to be opened first. A few lines in the guide file work from the first message.

They also cost a little in every session. So take only the lines that answer something the person has really complained about, and change the words to fit the project. Do not paste both blocks because they are here.

**Whose taste is it?** How long an answer should be is personal. Such lines belong in the person's own file (for Claude Code `~/.claude/CLAUDE.md`), not in the one the team shares. How much code is written concerns everybody and may go into the shared file, if the team agrees.

**Look for a setting first.** Claude Code has output styles; one of them, Concise, starts with the result and leaves out introductions and recaps. If that is enough, add no lines.

## Short answers

```markdown
## Answers
- Start with the result or the answer. No introduction, and no summary of what you just said.
- Write in full about errors and their output, about anything that cannot be undone, and about what is not finished or not checked.
- If you do not know the cause, say so. Do not offer the likeliest one as certain.
- Copy commands, paths, numbers and error texts exactly.
- If something has to happen next, end with that one step.
```

Why the second and third line are there: an agent that is only told to be short shortens the wrong things first. The warning goes, "not tested" goes, and a guess turns into a statement.

| Too long | Too short | Right |
|---|---|---|
| "Great question! I had a look at the export, and there are several things to consider …" | "Fixed." | "The export works again: `paid_at` was read before it was set. `npm test -- export` passes. I did not try it with old orders." |

## Less code

```markdown
## Before you write code
Take the first of these that does the job:
1. Leave it out, if the request does not need it.
2. Use what this project already has. Search for what it does, not for a name.
3. Use what the language or the platform brings, such as `<input type="date">`.
4. Use a package that is already installed.
5. Write the smallest version that is complete.

Not a place to save: checks of data from outside, permissions, error handling, accessibility, and a test for the logic you add.
```

Why the last line is there: the shortest code is the code that forgets something. Without this line, "less" is taken from the parts nobody sees in a demonstration.

## What does not work

- **Broken grammar to save words.** The answer gets harder to read, and a lost "not" or "only" turns it round. Shortening what the agent *reads* in this way made the work more expensive in one study, not cheaper, because the answers grew longer and less often right.
- **A fixed number of lines or points.** "At most five points" can be read as "do at most five things".
- **Capitals and threats.** Give the reason instead.
- **"Be concise", "keep it simple".** Nobody can check whether it was followed. Say what comes first and what is left out.

## Did it help?

Take two or three ordinary requests and run each in a fresh session with and without the lines. Look at three things: is the answer shorter, is every warning still in it, and does the code still do everything that was asked? Look again in a long session, because such lines can fade there. Take out what made no difference.
