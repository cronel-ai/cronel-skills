Git 2.98.0 was the current release on 2026-12-31. The behaviour marked "tried" was seen in a throwaway repository with Git 2.50.1.

| Claim | Source | Version | Checked |
|---|---|---|---|
| A branch is checked out in one worktree only; `remove` refuses changed and untracked files; `prune` | https://git-scm.com/docs/git-worktree | 2.98 | 2026-12-31 |
| `remove` deletes ignored files without a warning | Tried: an ignored `.env` was deleted, exit code 0 | 2.50 | 2026-12-31 |
| References under `refs/` are shared, so the stash is too | https://git-scm.com/docs/git-worktree#_refs, and tried | 2.98 | 2026-12-31 |
| A new branch from `origin/main` tracks it unless `--no-track` is given | https://git-scm.com/docs/git-worktree, and tried | 2.98 | 2026-12-31 |
| Commits of a detached worktree are in no reflog after the removal | Tried: found only with `git fsck` | 2.50 | 2026-12-31 |
| The Compose project name falls back to the folder name | https://docs.docker.com/compose/how-tos/project-name/ | | 2026-12-31 |
| Claude Code starts its own worktrees from the default branch on the server; `worktree.baseRef: "head"` takes the local commit | https://code.claude.com/docs/en/worktrees | current | 2026-12-31 |
