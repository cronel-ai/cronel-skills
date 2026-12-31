The rest is a way of working. It rests on our own reviews of work done by coding agents.

| Claim | Source | Version | Checked |
|---|---|---|---|
| `gh pr view --comments` does not print comments made on lines | https://cli.github.com/manual/gh_pr_view, and run against a public pull request | gh 2.100 | 2026-12-31 |
| An answer goes to `POST /repos/{owner}/{repo}/pulls/{number}/comments/{id}/replies`; the ID has to be that of the first comment in the thread | https://docs.github.com/en/rest/pulls/comments | current | 2026-12-31 |
| `fullDatabaseId` holds this ID, and `databaseId` is marked as deprecated | The schema at `api.github.com/graphql`, and compared on a public pull request | current | 2026-12-31 |
| Agents that were wrongly blamed broke working systems in up to 60% of tasks, strong ones even after they had confirmed that the work was right | https://arxiv.org/abs/2609.32616 | Dec 2026 | 2026-12-31 |
| `reviewThreads` with `isResolved`, `isOutdated`, `path`, `line` | https://docs.github.com/en/graphql/reference/pulls, and the query was run | current | 2026-12-31 |
