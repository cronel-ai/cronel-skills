---
name: crash-recovery
description: Makes work survive being cut off half way, with repeatable steps, a note of what is about to happen, recovery at the next start and safe clean-up. Use it when a job has several steps, writes files or calls another service, and a crash, deploy or restart may stop it.
license: MIT
metadata:
  version: "1.0"
---

# Crash recovery

Assume that the process can die after any line. A kill runs no `finally`, no `defer`, no exit handler. Recovery is what the next start does.

1. **Write down every step with an effect outside the process**, in order: rows, files, calls, child processes. For each gap between two steps, answer: what is left behind, and who notices?
2. **Close each gap** with the first of these that fits:
   - **One transaction** for everything in the same database.
   - **A repeatable step:** write the full state instead of "add one", and build the key from the work (`invoice-42`), not from the time or a random number.
   - **Intent first**, for a call to another system: save "about to charge, key K", then call with K, then save the result. At the next start, ask the other system about every open K.
3. **Give "unknown" its own state.** Cut off after the call is not "failed". Treating it as failed charges twice; treating it as done loses it.
4. **Save progress with the result**, in the same transaction and at each step. If the summary is written only at the end, a run that was cut off reads as "0 problems found".
5. **Replace files whole:** write a temporary file in the same folder, flush it, rename it. `/tmp` may be another disk, where a rename fails. Copy the code from `references/files.md`.
6. **Recover at start-up**, before new work is taken. Hold the lock through the operating system (`flock`), which lets go when the process dies. A file with a process number in it stays behind, and the number gets reused.
7. **Clean up only what is yours.** Mark what you create with its own folder and a run number. Before you delete, check the mark, check that its owner is not running, and check that nobody changed it since. A person may have worked in that folder after the crash. When in doubt, leave it and report it.
8. **Use the polite stop.** On `SIGTERM`, take no new work and hand back or finish the current step. Docker gives 10 seconds by default on Linux, Kubernetes 30. Your own waiting times have to add up to less.
9. **Test it by dying.** Stop the process at each gap (`references/files.md` has a harness), start it again, and compare the end state with a run that was not stopped. Stop it once during recovery too.

For jobs in a queue see the `background-jobs` skill.

Done when each gap has an answer, and the end state is the same whichever step it died at.
