# Commands to count and to provoke

Check the installed version first. Use a plugin only if the project already has it; otherwise use the loop at the end.

| Runner | Run one test many times | Random order, repeatable |
|---|---|---|
| Playwright | `--repeat-each=50 --workers=1`, then with the normal workers | `--shuffle`, `--shuffle <seed>` (1.64) |
| Vitest | `test(name, { repeats: 49 }, fn)` for the hunt only | `--sequence.shuffle --sequence.seed=<n>` |
| Jest | the loop below | `--randomize --seed=<n>`; shuffles only within a file |
| pytest | `--count=50 -x` with pytest-repeat | `--randomly-seed=<n>` or `=last` with pytest-randomly |
| Go | `go test -run '^TestName$' -count=100 -race ./pkg` | `-shuffle=on`, `-shuffle=<n>` |
| Rust, cargo-nextest | `--stress-count 100` (0.9.103) | |

Notes:

- **Go** keeps results. The same command twice may print `(cached)` without running. Any `-count` turns that off.
- **pytest-randomly** also sets the random seed again before every test. A failure can disappear with `-p no:randomly`; that alone tells you it is order or random data.
- **cargo-nextest** runs the repeats one after another, and each test in its own process. State shared inside one process will not show. Try `cargo test` too.
- **Playwright** starts a new worker after a failure. A test that is broken by its neighbour can therefore pass on the retry. `retryStrategy: 'isolated'` (1.62) retries at the end, alone, which hides exactly the failures that need load.
- To make retries visible on CI: `--fail-on-flaky-tests` in Playwright.

## A loop for any runner

```sh
logs=$(mktemp -d); failed=0; runs=50
for i in $(seq "$runs"); do
  npm test -- path/to/file.test.ts >"$logs/$i.log" 2>&1 || { failed=$((failed + 1)); echo "run $i failed"; }
done
echo "$failed of $runs failed, logs in $logs"
```

Check in one log that the test really ran. A wrong path gives 50 quiet passes with some runners.

## Provoke it

| Suspected cause | Turn it on |
|---|---|
| Slow machine | Run two copies of the suite at the same time, or limit the container to one CPU |
| A late answer | Delay that one response by two seconds in the mock or the route |
| Answers in the wrong order | Hold the first one until the second has arrived |
| Date and time | Set the clock to 23:59:59 on the last day of a month; run with `TZ=Pacific/Kiritimati`, then `TZ=America/New_York` |
| Another test | Run only the pair, in the order of the failing run |
| Shared data | Run the same test twice at once against one database |
| Animation | Slow it down in the test instead of turning it off |

## Find the neighbour

Take the order from the failing run. Keep your test last. Run it with the first half of the tests before it, then with the second half. Go on with the half that fails. 200 tests need about eight rounds. If both halves pass, two neighbours are needed together: add tests back in blocks.

If each round fails only sometimes, repeat each one often enough before you decide, or you will follow the wrong half.
