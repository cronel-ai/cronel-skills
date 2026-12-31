# Find a leak

Measure the same action many times, in one process, without other load. Take one snapshot after warming up and a second after 1,000 repeats. Compare what there is more of, and then ask what still points to it. That holder is the bug, not the object itself.

Taking a heap snapshot stops the program and can need as much memory again. On a server that people use, ask first, and take one instance out of traffic. A snapshot holds everything that was in memory, keys and personal data included. Do not attach it to a ticket.

| Runtime | How to look |
|---|---|
| Node.js | Start with `--heapsnapshot-signal=SIGUSR2`, then `kill -USR2 <pid>` twice. Open both files in the browser's memory panel and choose the comparison. `--heapsnapshot-near-heap-limit=2` writes one shortly before it runs out |
| Browser | Memory panel: snapshot, repeat, snapshot, compare. Search for "Detached" to find removed page elements that something still holds |
| Python | `tracemalloc.start()`, two calls of `take_snapshot()`, then `second.compare_to(first, "lineno")` |
| Python `asyncio` | `python -m asyncio ps <pid>` and `pstree <pid>` list the tasks of a running process (3.14 and later) |
| Go memory | `net/http/pprof`, then `go tool pprof -diff_base first.pb.gz second.pb.gz` |
| Go goroutines | `/debug/pprof/goroutineleak` names those that can never go on (1.27; an experiment in 1.26). Before that, compare two `goroutine` profiles |
| Java | `jcmd <pid> GC.class_histogram` twice; `jcmd <pid> GC.heap_dump file.hprof` for the holders |
| .NET | `dotnet-counters monitor -p <pid>` shows whether the heap grows. `dotnet-gcdump collect -p <pid>` twice, then compare the two `dotnet-gcdump report` lists. It forces a full collection, which can stop the program for a while. `dotnet-dump` for the holders (`gcroot`) |
| Open files | `lsof -p <pid>`, before and after |

## Usual holders

- A listener or subscription added on every call, screen or connection, and never removed.
- A map from id to state where success removes the entry and failure does not.
- A timer or interval that keeps its closure, and everything the closure can see.
- A cache without a largest size, or with a key that never repeats (a full address with a time in it, an object instead of its id).
- A promise, channel or future that nobody completes. Everything that waits for it stays.
- A small piece cut out of a large text or buffer, which keeps the large one alive.
- A connection or response body that was not read to the end or closed on the error path.

## It is not always a leak

- Memory that rises and then stays flat is a cache or a pool. Look at its limit.
- The runtime may keep freed memory instead of giving it back, so look at the used heap and not only at the size of the process.
- If the heap is flat and the process still grows, look outside the heap: native libraries, buffers, threads, child processes.

## Keep it fixed

Turn the measurement into a test: 200 warm-up rounds, collect, note the number, 1,000 rounds, collect, and compare with a margin. Count objects you own, such as listeners, entries or open handles, rather than bytes. A count is exact, and bytes are not.
