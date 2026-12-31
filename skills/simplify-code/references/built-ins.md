# Helpers the language has by now

Look for these before you keep, copy or write a helper. First find the oldest version the project supports: `engines` and `browserslist` in `package.json`, `requires-python` in `pyproject.toml`, the `go` line in `go.mod`. The version on this machine does not count.

## JavaScript

| Hand-written helper | Built in | Node.js | Safari |
|---|---|---|---|
| Deep copy, or `JSON.parse(JSON.stringify(x))` | `structuredClone(x)` | 17 | 15.4 |
| A copy, then sort | `list.toSorted(fn)` | 20 | 16 |
| Last match | `list.findLast(fn)` | 18 | 15.4 |
| Group into an object | `Object.groupBy(list, fn)` | 21 | 17.4 |
| Union or difference of sets | `a.union(b)`, `a.difference(b)` | 22 | 17 |
| A promise with its `resolve` outside | `Promise.withResolvers()` | 22 | 17.4 |
| A timer that aborts a request | `AbortSignal.timeout(ms)` | 17.3 | 16 |
| One signal out of several | `AbortSignal.any([a, b])` | 20.3 | 17.4 |
| Collect an async iterator | `Array.fromAsync(source)` | 22 | 16.4 |
| Escape text for a pattern | `RegExp.escape(text)` | 24 | 18.2 |
| Get from a map, or insert | `map.getOrInsert(key, value)` | 26 | 26.2 |

`structuredClone` is not a drop-in for the JSON trick: it keeps `Date`, `Map` and `undefined`, and it throws on functions. `Object.groupBy` returns an object without a prototype, so `result.hasOwnProperty` does not exist.

## Python

| Hand-written helper | Built in | Since |
|---|---|---|
| Cut a prefix by its length | `text.removeprefix("v")` | 3.9 |
| Pairs of neighbours | `itertools.pairwise(items)` | 3.10 |
| Read TOML with a package | `tomllib` | 3.11 |
| Wait for several tasks and cancel the rest on failure | `asyncio.TaskGroup()` | 3.11 |
| A time limit around several awaits | `asyncio.timeout(seconds)` | 3.11 |
| Pieces of n | `itertools.batched(items, n)` | 3.12 |
| Copy with one field changed | `copy.replace(item, field=value)` | 3.13 |
| Identifiers that sort by time | `uuid.uuid7()` | 3.14 |
| A dictionary that cannot change | `frozendict` | 3.15 |

`lstrip("v1.")` is not a prefix cut. It removes any of those characters, as many as there are.

## Go

| Hand-written helper | Built in | Since |
|---|---|---|
| Join several errors | `errors.Join` | 1.20 |
| `contains`, `indexOf`, sort for slices | package `slices` | 1.21 |
| Smaller or larger of two | `min`, `max` | 1.21 |
| First value that is not zero | `cmp.Or(a, b)` | 1.22 |
| `x := x` inside a loop | Not needed: each round has its own variable | 1.22 |
| `wg.Add(1)`, `go`, `defer wg.Done()` | `wg.Go(func() { … })` | 1.25 |
| `ptr(v)` helper | `new(v)` | 1.26 |
| `errors.As` with a variable before it | `errors.AsType[T](err)` | 1.26 |

The loop variable depends on the `go` line in `go.mod`, not on the compiler: a module that says 1.21 keeps the old behaviour under a new compiler.

From Go 1.26, `go fix` rewrites many old forms by itself. Commit first, run it on its own, and read the diff.
