| Claim | Source | Version | Checked |
|---|---|---|---|
| `--repeat-each`, `--shuffle [seed]` (1.64), `--fail-on-flaky-tests` | https://playwright.dev/docs/test-cli, https://playwright.dev/docs/release-notes | 1.66 | 2026-12-31 |
| A worker is replaced after a failure; `retryStrategy: 'isolated'` runs retries last, one at a time (1.62) | https://playwright.dev/docs/test-retries | 1.66 | 2026-12-31 |
| `repeats` test option; `--sequence.shuffle`, `--sequence.seed` (a top-level `--seed` replaces it from 5.2, not yet released) | https://vitest.dev/config/sequence, https://vitest.dev/api/test | 5.1.2 | 2026-12-31 |
| `--randomize` shuffles within a file; `--seed` | https://jestjs.io/docs/cli | current | 2026-12-31 |
| `--count`, `-x` with pytest-repeat | https://github.com/pytest-dev/pytest-repeat | current | 2026-12-31 |
| Random order and seed, `--randomly-seed=last`, resets the random seed before each test | https://github.com/pytest-dev/pytest-randomly | current | 2026-12-31 |
| `-count`, `-shuffle`; successful results are cached unless a flag such as `-count` is used | https://pkg.go.dev/cmd/go#hdr-Testing_flags | current | 2026-12-31 |
| `--stress-count` since 0.9.103, repeats run one after another | https://nexte.st/docs/features/stress-tests/ | 0.9.155 | 2026-12-31 |
| 0.95^20 = 0.36; 59 clean runs are needed for 95% confidence at 1 in 20, 299 at 1 in 100 | Computed: log(0.05) / log(1 - rate) | | 2026-12-31 |
