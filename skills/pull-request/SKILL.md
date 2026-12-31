---
name: pull-request
description: Prepares a pull request that a reviewer can understand and check in one sitting, with the reason, the evidence and the places that need attention. Use it when you open or update a pull request, when a branch has grown too large to review, or when its checks are red.
license: MIT
metadata:
  version: "1.0"
---

# Pull request

A reviewer has a few minutes. Give them one change, its reason, and the spot where you are least sure.

1. **Read the house rules:** the template, the contribution guide, two requests merged lately. They win over this skill.
2. **Look at what you are really sending:**
   ```sh
   git fetch origin
   git log --oneline origin/main..HEAD
   git diff --stat origin/main...HEAD   # three dots: only your side
   ```
   Go through it file by file. Take out what the task did not need: reformatted lines, debugging output, a changed lock file nobody asked for, notes to yourself.
3. **Split when there are two reasons in it.** First the change that keeps the behaviour (moving, renaming), then the one that changes it. When the second needs the first, base its branch on the first one. GitHub can manage such a chain as a stack (preview since July 2026, one repository only, no forks). Without that, after a squash merge of the first you have to move the second: `git rebase --onto origin/main <old tip of the first>`.
4. **Write what the diff cannot say:**
   - why, with a link to the issue;
   - how you tried it: the command and its result, a picture before and after for a screen, and what you did not try;
   - where to look: the riskiest line, a decision you doubt, what you left out on purpose;
   - what others have to do: a migration, a new setting, an order of release;
   - how to go back, if it is more than a revert.

   Do not retell the diff file by file.
5. **Compare the text with the final diff.** After later commits it often promises things that are no longer in there.
6. **Open as a draft** until your own checks have passed. On GitHub, code owners are asked for a review only when a draft becomes ready. `Closes #12` works only when the target is the default branch.

**Red checks:** read the first error in the log, repeat it on your machine, repair the cause. Do not run it again until it is green, and do not switch a check off. If it also fails on the main branch, show that with a link.

**After the review has begun,** add commits instead of rewriting the ones people have read, unless the project wants it otherwise. For the answers, use the `review-feedback` skill.

**Stop and ask** before you push, open, mark as ready or merge, unless the person asked for exactly that. Other people get a message each time.

Done when the diff has one reason, every claim in the text can be seen in the diff or the evidence, and the checks have finished.
