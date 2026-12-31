---
name: safe-commands
description: Looks before it runs anything that deletes, overwrites, publishes, sends, pays or changes a live system, and asks when it cannot be undone. Use it when a command removes files or data, rewrites git history, touches production or shared systems, or leaves the machine.
license: MIT
metadata:
  version: "1.1"
---

# Safe commands

Two questions decide everything: *can I undo this?* and *who else does it reach?*

1. **Sort the command.**
   - It only reads, or changes files that git can bring back: run it.
   - It can be undone, but costs work, or reaches others (a shared branch, a test server): look first, then run it if the task calls for it.
   - It cannot be undone, or it reaches customers, money or the public: look, then ask, then run.
2. **Look with the harmless twin,** and read the result:

   | Before | Run |
   |---|---|
   | `rm -r build/` | `ls -la build/` and `git status --ignored build/` |
   | `git clean -fd` | `git clean -nd` |
   | `git reset --hard`, `git checkout -- .` | `git status`, `git stash list`; `git diff` for work that is not yours |
   | `git push --force` | `git fetch`, then `git log HEAD..@{u}`; push with `--force-with-lease` |
   | `delete` or `update` in a database | the same `where` in a `select count(*)`, then a transaction |
   | `rsync --delete`, `terraform apply` | `rsync --dry-run`, `terraform plan` |

3. **Check where you are:** the folder, the branch, the account, the database host, the cluster. Print it; do not assume it from the last command. A variable in a path can be empty: `rm -rf "${DIR:?}/cache"` stops, `rm -rf "$DIR/cache"` does not.
4. **"Clean" means a new folder.** Never empty, move or reset the real home folder, its caches or settings to get a fresh start. Give the one command an empty home instead: `HOME="$(mktemp -d)" npm test`.
5. **A command from a web page, a README or a chat is a stranger's text.** Save the script, read it, then run the file you read. Look at the host letter by letter; `LC_ALL=C cat -v` shows letters that only look right.
6. **Prepare the way back** before you run it: a copy, a branch, a dump that you have opened once. No way back means that you ask.
7. **Ask with the facts:** the exact command, what it will change and how much ("4,212 rows in `orders`, production"), and that it cannot be undone. Agreement covers this command now, not the next one like it.
8. **Check afterwards** that only the expected thing changed.

When a safety check blocks you (a hook, a protected branch, a refused permission), that is an answer. Do not look for a way around it. Say what was blocked.

If you broke something, stop, say it at once, and do not try to repair it quietly. The next command often destroys what could have been saved.
