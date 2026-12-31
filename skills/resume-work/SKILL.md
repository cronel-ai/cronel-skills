---
name: resume-work
description: Takes over work that was left unfinished, by finding out what is really there before continuing. Use it when you continue after a break, a crash or a shortened conversation, or take over a branch from another person or agent.
license: MIT
metadata:
  version: "1.1"
---

# Resume work

The notes say what somebody believed. The files say what is true. Read both, and trust the files.

1. **Do not change anything yet.** First look:
   - `git status`, `git stash list`, `git worktree list`, `git log --oneline -15`, and the diff against the main line;
   - an operation that stopped half way: a merge or rebase in progress, a lock file, a migration that ran partly, a process that is still running;
   - notes: the task, the last report, a to-do or progress file, comments on the change.
2. **Is somebody still at it?** Recent changes that nobody explains, a running process or a fresh lock may belong to a person or another agent. Ask before you take over.
3. **Save what is there.** Commit unfinished files to a branch marked as unfinished, or copy them. Do not clean up, reset or drop a stash. You do not know yet what is worth something.
4. **Run the build and the tests** and write down the result. This is your starting point. You must be able to tell later what was already broken.
5. **Compare the claims with the facts.** Make three lists from the task's "done when":
   - *done:* you checked it yourself;
   - *begun:* what is missing;
   - *not begun.*
   A ticked box or a note that says "done" counts as begun until you have seen it work. An explanation in the notes ("it is the cache") is a claim as well: test it before you build on it. After a shortened conversation, look for a task in `git log` before you do it again.
6. **Find out why it stopped.** Tired, interrupted, or stuck? If it was stuck, the notes or the last commits show on what. Do not walk into the same wall.
7. **Decide whether to continue or start again.** If you cannot explain the half-finished code after a fair look, a fresh start with what it taught you is often shorter. Say so before you throw work away that is not yours.
8. **Continue with the smallest step** that leaves everything working, and write down where you are.

Done with the taking over when you can say in three sentences what works, what does not, and what comes next.
