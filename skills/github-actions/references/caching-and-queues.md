# Speed, caching and queues

Open three recent runs first and see where the time goes. Installing, waiting for a runner and one slow test file each need a different answer.

## Stop outdated runs, but not deployments

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```

For a deployment:

```yaml
concurrency:
  group: production
  queue: max
```

- Stopping a deployment halfway leaves half a release.
- Without `queue: max`, only one run may wait. A third one replaces the waiting one, which then never runs. That is fine when the newest version contains all the others, and wrong when each run does its own work.
- `queue: max` holds up to 100 and cannot be combined with `cancel-in-progress: true`.
- Leave `github.workflow` out of the group name and two workflows stop each other.

## Caching

- Cache what the package manager **downloads**, not the installed folder. `node_modules` fits one operating system and one Node.js version, and `npm ci` deletes it anyway.
- The setup actions do it: `cache: 'pnpm'` in `actions/setup-node`. Since v5 it caches by itself when `package.json` names npm as its package manager. In a job that publishes, switch it off with `package-manager-cache: false`.
- Put the lock file, the operating system and the tool's version in the key: `${{ runner.os }}-node24-${{ hashFiles('**/package-lock.json') }}`.
- A cache made on one branch is not visible to another, only those of the default branch are. Let a `push` on the default branch fill it, or every new pull request starts cold.
- An entry is never changed. If the content should change, the key has to.
- A job must also pass without the cache. Try that once.

## Which runs are needed

- A required check in a workflow that is skipped by `paths:` stays "pending" and blocks the merge. A **job** skipped by `if:` counts as passed. So start the workflow always, and decide inside with `if:`.
- A last job that collects the others needs `if: always()` and has to look at their results. A job that is skipped because the one before failed counts as passed:
  ```yaml
  all-green:
    needs: [lint, test]
    if: always()
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: exit 1
        if: contains(needs.*.result, 'failure') || contains(needs.*.result, 'cancelled')
  ```
- `push` and `pull_request` without a branch filter run everything twice. Limit `push` to the default branch.
- Events made with `GITHUB_TOKEN` mostly start no other workflow. That is why a tag pushed by a workflow does not start the release.

## Schedules

Runs at the full hour are often late and may be dropped. Choose an odd minute. In a public repository, schedules stop after 60 days without activity.
