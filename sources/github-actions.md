Current on 2026-12-31: `actions/checkout` 7.0.1, `actions/setup-node` 7.2.0, `actions/cache` 6.1.0.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Permissions that are not listed become none; default job limit 360 minutes | https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax | | 2026-12-31 |
| `pipefail` only when `shell: bash` is written | https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#exit-codes-and-error-action-preference | | 2026-12-31 |
| Lockfiles generally available 2026-10-28; cover transitive actions, not reusable workflows | https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/, https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles | | 2026-12-31 |
| `gh actions-lock`; not for GitHub Enterprise Server | https://github.com/github/gh-actions-lock | | 2026-12-31 |
| Commit of checkout v7.0.1 | `git ls-remote https://github.com/actions/checkout 'refs/tags/v7.0.1*'` | 7.0.1 | 2026-12-31 |
| Foreign text goes through an environment variable | https://docs.github.com/en/actions/reference/security/secure-use | | 2026-12-31 |
| `pull_request_target` blocked by default in public repositories from 2026-12-02 | https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/ | | 2026-12-31 |
| Which code and which rights each event has; `workflow_run` artifacts are untrusted | https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target | | 2026-12-31 |
| Checkout 7 refuses fork code in `pull_request_target` and `workflow_run`; `allow-unsafe-pr-checkout` | https://github.com/actions/checkout/blob/main/README.md | 7.0.0 | 2026-12-31 |
| Read-only cache for untrusted events; `cache-mode` | https://github.blog/changelog/2026-06-26-read-only-actions-cache-for-untrusted-triggers/, https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching | | 2026-12-31 |
| One waiting run by default, `queue: max` up to 100, not together with `cancel-in-progress: true` | https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency | | 2026-12-31 |
| Caches are visible to the own, the base and the default branch | https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching | | 2026-12-31 |
| Automatic caching in setup-node, `package-manager-cache: false` | https://github.com/actions/setup-node/blob/main/README.md | 7.2.0 | 2026-12-31 |
| Skipped workflow stays pending, skipped job counts as success, dependent jobs need `always()` | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/troubleshooting-required-status-checks | | 2026-12-31 |
| Late schedules, 60 days, default branch only, events made with `GITHUB_TOKEN` | https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows | | 2026-12-31 |
| Subject with numbers for repositories created, renamed or transferred after 15 July 2026; not on Enterprise Server | https://docs.github.com/en/actions/reference/security/oidc |  | 2026-12-31 |
| `uses: $/path`, runner 2.336.0 or later | https://github.blog/changelog/2026-07-30-reference-same-repository-actions-with-self-repository-syntax/ | 2.336.0 | 2026-12-31 |
| Meaning of the `author_association` values | https://docs.github.com/en/graphql/reference/enums#commentauthorassociation |  | 2026-12-31 |
