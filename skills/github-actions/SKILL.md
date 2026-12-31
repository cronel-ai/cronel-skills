---
name: github-actions
description: Writes and repairs GitHub Actions workflows that are fast and give strangers no way to your secrets, with small permissions, locked actions, safe handling of pull requests, caching and time limits. Use it when you add or change a file in .github/workflows, or when CI is slow, unsafe or stuck.
license: MIT
metadata:
  version: "1.1"
---

# GitHub Actions

A workflow runs with the keys of the repository. First settle who can start it and what they can put into it. Then make it fast.

1. **Read what is there:** the other workflows, `.github/workflows/actions.lock`, and which checks are required. Renaming a required job blocks every pull request, because the old name never reports.
2. **Close it first, then open what the job needs:**
   ```yaml
   permissions:
     contents: read        # everything not listed becomes none
   defaults:
     run:
       shell: bash         # adds pipefail; without it, `npm test | tee log` is always green
   jobs:
     test:
       runs-on: ubuntu-latest
       timeout-minutes: 15 # the default is 360
       steps:
         - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
           with:
             persist-credentials: false
   ```
   Give more rights to one job, not to the file.
3. **Lock the actions.** A tag can be moved to other code.
   - With an `actions.lock` (general since October 2026, not on Enterprise Server): keep readable tags, and run `gh actions-lock` after every change of a `uses:` line. Reusable workflows are not covered; pin those by commit.
   - Otherwise: the full commit, with the version as a comment. Look the commit up, never write it from memory: `git ls-remote https://github.com/actions/checkout 'refs/tags/v7*'`. When a line ends in `^{}`, take that one.
   - An action in the same repository: `uses: $/path` takes it from the commit that is running, without a checkout. Runners before 2.336.0 do not know this.
4. **Never put foreign text into a script.** Titles, branch names, comments and commit messages are written by strangers, and `${{ }}` is pasted in before the shell starts:
   ```yaml
   # wrong
   - run: echo "${{ github.event.pull_request.title }}"
   # right
   - run: echo "$TITLE"
     env:
       TITLE: ${{ github.event.pull_request.title }}
   ```
5. **Pull requests from forks:** use `pull_request`. Before you write `pull_request_target`, `workflow_run` or `issue_comment`, read `references/untrusted-pull-requests.md`. The rules changed in 2026.
6. **Make it fast:** stop outdated runs, cache downloads, run independent jobs side by side. Read `references/caching-and-queues.md` first; a deployment must not be stopped that way.
7. **Try it.** Push it on a branch and read the run. `schedule` and `workflow_dispatch` need the file on the default branch. Make the job fail once on purpose; a check that cannot fail protects nothing.

**Stop and ask** before you add a secret, give write permissions, install the `gh` extension, change a repository setting, or run a workflow that publishes.

Done when every job has a time limit and the smallest rights, each action is locked, and you have seen one green and one red run.
