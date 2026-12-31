---
name: memory-and-timeouts
description: Gives every call a time-out and every queue, cache and upload a limit, releases listeners and handles, and shows how to find a leak. Use it when something hangs, memory keeps growing, or you add a network call, a cache, a queue, a timer or a child process.
license: MIT
metadata:
  version: "1.1"
---

# Memory and time-outs

Two questions for each new line: how long can this wait, and how large can this get? "For ever" and "without end" are the defaults more often than people think.

1. **List what waits:** network calls, queries, locks, child processes, a read from a queue, the first line of a program you started. Set a time-out on each, even if the library has one. Defaults run from none to 7 days; look yours up in `references/defaults.md`.
2. **Know which time-out you set.** Many count the silence between two pieces of data, so a server that sends one byte now and then keeps you for ever. Add a limit for the whole call.
3. **Add the times up.** Three tries of 10 seconds do not fit into a request that ends after 15, and 10 seconds per address is a minute for six addresses. The inner limit has to be shorter than the outer one.
4. **Stop the work, not only the waiting.** Pass the signal or the context on. `Promise.race` with a timer leaves the call running. Killing a shell leaves the programs it started; put them in their own group and end the group:
   ```python
   p = subprocess.Popen(cmd, start_new_session=True)
   try:
       p.wait(timeout=30)
   except subprocess.TimeoutExpired:
       os.killpg(p.pid, signal.SIGKILL)
       p.wait()
   ```
   After a time-out you do not know whether the work was done. Do not report it as failed.
5. **List what grows:** maps by id, caches, queues, listeners, logs in memory, temporary folders. Each needs a largest size and an answer to "what happens when it is full": refuse, wait, or drop the oldest. For a map by id: who removes the entry when the id is finished?
6. **Limit input before you read it.** Check the size while reading, not after parsing. Page every "load all". Run at most a fixed number at once; `Promise.all` over 10,000 items opens 10,000 calls.
7. **Pair each open with a close on every path**, also on error, cancel and leaving the screen: `with`, `defer`, `using`, or the clean-up function next to the line that subscribes.
8. **Prove a leak before you fix one.** Warm up, repeat the action 1,000 times, collect garbage, measure, and do it again. Growth per action is a leak; a high but flat line is not. Follow `references/find-a-leak.md` for your language.

Done when you can name the time-out and the limit for each item on both lists, a test shows what happens when each new one is reached, and 1,000 repeats leave memory and open handles where they were.
