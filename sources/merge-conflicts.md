Git 2.98.0 was the current release on 2026-12-31. The commands were also tried in a throwaway repository with Git 2.50.1.

| Claim | Source | Version | Checked |
|---|---|---|---|
| In a rebase, ours is the branch rebased onto and theirs is the own work | https://git-scm.com/docs/git-rebase#Documentation/git-rebase.txt---merge, and tried | 2.98 | 2026-12-31 |
| Sides for `stash pop` | Tried with `git show :2:` and `:3:` | 2.50 | 2026-12-31 |
| `git checkout --conflict=zdiff3` writes the conflict again with the origin | https://git-scm.com/docs/git-checkout, and tried | 2.98 | 2026-12-31 |
| `git log --merge` works in a merge and in a rebase | https://git-scm.com/docs/git-log, and tried in both | 2.50 | 2026-12-31 |
| `git diff --check` reports leftover conflict markers | https://git-scm.com/docs/git-diff, and tried | 2.98 | 2026-12-31 |
| `--remerge-diff` compares the merge commit with the automatic merge | https://git-scm.com/docs/git-show, and tried | 2.98 | 2026-12-31 |
| `ORIG_HEAD` is the old tip after a rebase; `range-diff` pairs commits | https://git-scm.com/docs/git-range-diff, and tried | 2.50 | 2026-12-31 |
| `git merge --abort` may fail to bring back changes that were not committed | https://git-scm.com/docs/git-merge | 2.98 | 2026-12-31 |
