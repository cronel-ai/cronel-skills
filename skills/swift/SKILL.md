---
name: swift
description: Writes and reviews Swift that passes strict concurrency checking for real reasons, keeps actor state right across await, and leaks no objects. Use it when you write or fix Swift outside the view layer, move code to Swift 6, or face errors about Sendable, actors or isolation.
license: MIT
metadata:
  version: "1.1"
---

# Swift

The hard part of today's Swift is isolation: which actor a piece of code runs on. Two settings decide it, so the same code can be right in one project and wrong in another.

1. **Read the settings before you write.** In `Package.swift`: the tools version, `swiftLanguageMode`, `defaultIsolation`, `enableUpcomingFeature`. In Xcode: *Swift Language Version*, *Default Actor Isolation*, *Approachable Concurrency*. Then `swift --version`. **Before you write or repair `async` code, read `references/concurrency.md`:** it says what each setting changes.
2. **An isolation error is a question: who owns this data?** Answer in this order:
   - make it a value type, or a `let`;
   - keep it on one actor, for UI state the main actor;
   - give it its own actor when several places change it.

   `@unchecked Sendable`, `nonisolated(unsafe)` and `@preconcurrency` turn the check off. Use one only with a comment that names the lock or queue that protects the data. Do not spread `@MainActor` just to make an error go away; heavy work then runs on the main thread.
3. **Actor state can change at every `await`.** Another call may run in between. Check again after it, or store the running task before you wait:
   ```swift
   if let running = tasks[key] { return try await running.value }
   let task = Task { try await load(key) }
   tasks[key] = task          // set before the await
   defer { tasks[key] = nil }
   return try await task.value
   ```
4. **Say who cancels each `Task {}`.** It outlives the scope that made it. Prefer `async let` or a task group. Cancelling only sets a flag, so long loops call `try Task.checkCancellation()`. An error inside a `Task` that nobody awaits is lost.
5. **Look for cycles where a closure is stored:** callbacks, timers, observers, and tasks that loop over a stream. These need `[weak self]`. A `Task` that ends by itself does not. `guard let self` before an endless loop holds the object for good; take it inside the loop.
6. **No force unwrap and no forced `try` on anything from outside.** Unwrap with `guard` and an error that says what was missing. `try?` hides the reason; use it only when the reason does not matter.
7. **Resume a continuation exactly once on every path,** also on errors and early returns. Zero times hangs the caller, twice is a crash.

Then build and test in the project's own language mode, not a looser one. Compare warnings with the state before your change.

Done when the build adds no warning, every escape from the checker has its reason in a comment, and each stored closure and task has an owner that ends it.
