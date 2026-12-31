The steps are a way of working. The facts are in `references/find-the-commit.md`. "Tried" means: seen in a throwaway repository with Git 2.50.1. Git 2.98.0 was the current release.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Exit codes of the check: 0 good, 125 skip, 1 to 127 bad, above that the search ends | https://git-scm.com/docs/git-bisect, and tried | 2.98 | 2026-12-31 |
| A check inside the repository that older commits do not have, wrapped so that it returned 1, named commit 2 instead of 7; the same check outside named 7 | Tried | 2.50 | 2026-12-31 |
| Each worktree has its own search state (`refs/bisect`) | https://git-scm.com/docs/git-worktree, and tried | 2.98 | 2026-12-31 |
| `--first-parent`, a search limited to a path, `--term-old` and `--term-new`, and several candidates after skipped commits | https://git-scm.com/docs/git-bisect, and tried | 2.98 | 2026-12-31 |

"One in twenty-four" is arithmetic: 0.9 to the power of 30 is 4.2%.
