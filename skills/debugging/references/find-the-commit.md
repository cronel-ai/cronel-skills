# Find the commit that broke it

Use this when it worked once and does not work now. Tried with Git 2.50. The documentation of 2.98 describes the same behaviour.

## Before you search

1. **Run the old version today.** Take a commit or a release that was good and make the check there. If it fails now as well, the code is not what changed. Look at packages, data, settings, certificates, the clock.
2. **Write the check outside the repository.** Git swaps the files at every step. A test that was added last week does not exist in older commits, and "not found" is then counted as "broken". In our trial this blamed commit 2 instead of commit 7.
3. **Let it look for this error, not for any error.** An old version may fail for another reason.

```sh
#!/bin/sh
# ../check/check.sh    0 = good, 1 = bad, 125 = cannot be tested
npm ci --silent && npm run --silent build || exit 125
out=$(node dist/cli.js export --month 2026-11 2>&1)
case "$out" in
  *"paid_at is empty"*) exit 1 ;;
  *"rows exported"*) exit 0 ;;
  *) exit 125 ;;
esac
```

What the exit code means to `git bisect run`:

| Code | Meaning |
|---|---|
| 0 | good |
| 125 | skip this commit, for example because it does not build |
| 1 to 127, except 125 | bad. That includes 126 and 127, "cannot be run" and "not found" |
| 128 and above | the search is broken off |

Run the check by hand on the good and on the bad version first. If it cannot tell these two apart, the rest is guessing.

## Search in a folder of its own

The search checks out one commit after the other. In the person's folder this collides with uncommitted work and with a running server. A worktree has its own search state:

```sh
git worktree add --detach ../app-bisect HEAD
cd ../app-bisect
git bisect start HEAD v2.3.0          # first the bad one, then the good one
git bisect run sh ../check/check.sh
git bisect log > ../check/bisect.log  # keep it before the reset
git bisect reset
```

Afterwards leave the folder and remove it with `git worktree remove ../app-bisect`.

## Traps

- **It fails only sometimes.** One lucky run marks a bad commit as good, and everything after that is wrong. Repeat the check inside the script, and count one failure as bad. If it fails in one run out of ten, thirty runs still miss it on about one bad commit in twenty-four.
- **The good version is only assumed.** "It worked in March" is a memory. Run it.
- **The check changes something shared.** Old versions bring old migrations. Give the search a database of its own, never the one others use.
- **Many commits do not build.** Git then ends with several candidates. Read those, or narrow the search with a path: `git bisect start HEAD v2.3.0 -- src/export`.
- **The branch has many merges.** `git bisect start --first-parent …` looks only at the main line and names the merge that brought the error. Then search inside that branch.
- **Fixed instead of broken.** To find the commit that repaired something, use `git bisect start --term-old=broken --term-new=fixed HEAD v2.3.0`, and turn the exit codes round: 0 while it is broken, 1 once it works.

## After the search

1. Check the result: the commit it names is bad, and the one before it is good. Two runs.
2. Read its diff. If nothing in it can cause the error, the check measured something else.
3. The commit is where it became visible. It is not always the cause: it may have uncovered an older mistake. Go back to `SKILL.md` and explain how the change leads to what the person sees.
4. Do not simply take the commit back. Look at what it was for, and what has been built on it since.
