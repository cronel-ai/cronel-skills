# Pull requests from strangers

| Event | Whose code runs | Secrets | Token |
|---|---|---|---|
| `pull_request` from a fork | theirs | none | read only |
| `pull_request_target` | yours, from the default branch | yes | can write |
| `workflow_run`, `issue_comment` | yours, from the default branch | yes | can write |

The last two rows are safe until a step fetches the stranger's code and does something with it. `npm install`, a build, a test, a linter with a configuration file: all of them run code from the pull request. So does an artifact from a fork's run once you execute it.

## What changed in 2026

- **`pull_request_target` is blocked by default in public repositories** since 2 December 2026. Blocked runs show up in the policy insights. A maintainer can allow it for one workflow file in an Actions event policy. Private and internal repositories and Enterprise Server are not affected.
- **`actions/checkout` from v7** refuses to fetch a fork's code in `pull_request_target` and `workflow_run`. `allow-unsafe-pr-checkout: true` turns that off. Do not set it to make an error go away. `git fetch` and `gh pr checkout` in a script are not covered by this protection.
- **The cache is read-only** for events that strangers can start, when they run on the default branch. Before, a poisoned entry could reach a trusted job. A `cache-mode: write` in such a workflow opens the hole again.

## You need a secret or a comment on the pull request

Split it in two:

1. A `pull_request` workflow without secrets builds and tests, and stores its result as an artifact, for example a number in a text file.
2. A `workflow_run` workflow with `pull-requests: write` reads the file and writes the comment. It does not check out the fork's code. It treats the file as foreign text: check that the pull request number is a number, and pass values through `env`.

Often the job summary is enough, and the second workflow is not needed: `cat result.md >> "$GITHUB_STEP_SUMMARY"`.

For labels or greetings, `pull_request_target` without any checkout is fine once the policy allows it.

## Commands in comments

Anybody can write `/deploy` under a pull request of a public repository, and `issue_comment` starts with your secrets. Check who wrote it, in the `if:` of the job:

```yaml
if: >-
  github.event.issue.pull_request &&
  startsWith(github.event.comment.body, '/deploy') &&
  contains(fromJSON('["OWNER","MEMBER","COLLABORATOR"]'), github.event.comment.author_association)
```

`CONTRIBUTOR` is not enough: it only means that something by this person was merged once. `MEMBER` is anybody in the organization; leave it out if that is too wide. The author can also push new code between the comment and the run, so name the commit in the command and check out exactly that one.

## More openings

- **Values in `$GITHUB_ENV` and `$GITHUB_OUTPUT`:** a line break in foreign text adds another variable. Do not write foreign text there.
- **Self-hosted runners** on a public repository: a stranger's code stays on your machine after the job. Use hosted runners for public repositories.
- **Cloud keys:** use OpenID Connect with `id-token: write` in the one job that needs it, and limit the trust to the repository and the branch or environment. Then there is no long-lived key to steal. Repositories created, renamed or transferred after 15 July 2026 send a subject with numbers in it: `repo:OWNER@ID/REPO@ID:ref:refs/heads/main`. A rule copied from an older repository refuses them. Print the subject once and take it from there; do not help yourself with a `*`.
- **Production secrets** belong in an environment with required reviewers, not in the repository.
- **`secrets: inherit`** hands every secret to the called workflow. Name the ones it needs.
- A secret in changed form, such as base64, is not hidden in the log. Hide it with `::add-mask::`.

## Look through a repository

```sh
grep -rnE 'pull_request_target|workflow_run|issue_comment|self-hosted|write-all|secrets: inherit|allow-unsafe' .github/
grep -rnE '\$\{\{ *github\.(event|head_ref)' .github/
```

Check every hit of the second command: inside `run:` or inside a script input it is an injection, under `env:` or `with:` usually not.
