---
name: merge-conflicts
description: Resolves conflicts in a merge, a rebase or a cherry-pick by finding out what both sides wanted, and shows afterwards that nothing was dropped. Use it when git reports a conflict, when a branch has to catch up with main, or when something disappeared after a merge.
license: MIT
metadata:
  version: "1.0"
---

# Merge conflicts

A conflict asks what two people wanted. "Take ours" answers another question and quietly deletes somebody's work.

1. **Note the way back:** `git rev-parse HEAD`. Commit your own open changes before you start; `git merge --abort` cannot always bring them back.
2. **Know which side is which.** The words swap:

   | You run | `ours` is | `theirs` is |
   |---|---|---|
   | `merge`, `cherry-pick` | the branch you are on | what comes in |
   | `rebase` | the branch you move onto | your own commit |
   | `stash pop` | the current files | your stash |

   So in a rebase, `git checkout --ours <file>` throws your own change away.
3. **For each file, see the origin and the reasons:**
   ```sh
   git checkout --conflict=zdiff3 <file>    # adds the common origin; discards edits in this file
   git log --merge --left-right -p -- <file>
   ```
   Say in one sentence what each side wanted. Then write the version that gives both. If they contradict each other, ask the person.
4. **Special cases:**
   - *Deleted here, changed there:* find where the code went and make the change there.
   - *Lock file:* never by hand. Resolve the manifest, take the target branch's whole lock file, then run the package manager's install so that it adds your packages. Deleting the lock file updates everything.
   - *Generated file or snapshot:* resolve the source, generate again, read the result.
   - *Two migrations with the same number:* rename the one that has not run anywhere.
5. **Look for conflicts git did not report.** One side renames a function, the other adds a call to it: this merges cleanly and is broken. Look through the files both sides changed, and search for names that one side removed.
6. **Check before you commit.** `git add` also accepts a file with markers in it:
   ```sh
   git diff --name-only --diff-filter=U   # has to be empty
   git diff --cached --check              # finds markers that were left
   ```
   Then build, and run all the tests, not only those of your side.
7. **Check that nothing got lost.** After a merge, `git show --remerge-diff` shows only what was decided by hand. After a rebase, `git range-diff origin/main ORIG_HEAD HEAD` pairs old and new commits; a commit without a partner needs an explanation.

Do not use `-X ours`, `-X theirs`, `-s ours` or `rebase --skip` to get through, unless you can say what is dropped and the person agrees.

**Stop and ask** before you force-push a branch that others use.

Report for each file what each side wanted and what you kept. Name anything that was dropped.
