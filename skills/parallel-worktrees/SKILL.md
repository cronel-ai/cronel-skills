---
name: parallel-worktrees
description: Lets several agents or tasks work on one repository at the same time with git worktree, each with its own ports, database and packages, and clears up without losing work. Use it when tasks should run side by side, when you need a second checkout, or when old worktrees have to go.
license: MIT
metadata:
  version: "1.1"
---

# Parallel worktrees

A worktree separates the files, and nothing else. Branches, stash, hooks, ports, databases and the processor are still shared.

1. **See who is there:** `git worktree list`. Do not touch the others. Give no two tasks the same files.
2. **Create it beside the repository, not inside it.** Inside, searches, watchers and test runners find every file twice.
   ```sh
   git fetch origin
   git worktree add --no-track -b fix-login ../app-fix-login origin/main
   ```
   Without `--no-track`, the new branch follows `origin/main`; depending on the settings, a plain push then goes to main. A branch can be checked out in one worktree only. Take another name, not `--force`.
   Worktrees that an agent's own tool makes may start elsewhere: in Claude Code from the server's default branch, without unpushed commits, unless `worktree.baseRef` is `"head"`.
3. **Give it its own surroundings.** Ignored files do not come along.

   | Thing | What to do |
   |---|---|
   | `.env` | Copy it, then change port and database. Do not link it |
   | Packages | Install them. A link to another tree's `node_modules` changes that tree too |
   | Ports | A range per tree: 3100, 3200 |
   | Database | One per tree. A migration in one breaks the code in the others |
   | Compose | Set `COMPOSE_PROJECT_NAME`. The default is the Compose file's folder; with `docker/` in every tree, they share containers and volumes |

4. **Hand out what cannot be merged:** lock files, migration numbers, generated files. One task at a time changes them; the others rebase.
5. **Commit instead of `git stash`.** All worktrees share one stash, and `pop` can take another task's work.
6. **Watch the machine.** Full test runs side by side slow each other down, and a passed time limit looks like a bug.
7. **Bring the work back one by one:** move onto the new main, test, merge.

**Clear up.** Look first:

```sh
git -C ../app-fix-login status --short --ignored
git -C ../app-fix-login log --oneline origin/main..HEAD   # not in main yet
git worktree remove ../app-fix-login
```

- `remove` refuses changed or new files. It deletes **ignored** files without a word: `.env`, a local database, uploads.
- Commits made without a branch are hard to find after the removal. Give them a branch first.
- After a squash merge, `git branch -d` says "not fully merged". Compare the content before you use `-D`.
- Stop its servers and containers first.

**Stop and ask** before `--force`, before you drop a database, and before you remove a worktree you did not create. If a folder was deleted by hand, `git worktree prune` clears the entry.

Done when every remaining worktree has an owner, and no commit exists only in a removed one.
