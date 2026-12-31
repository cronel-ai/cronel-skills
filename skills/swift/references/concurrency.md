# Isolation, settings and versions

Checked on 2026-12-31, when Swift 6.4 was the newest release. Compare with `swift --version`: the compiler that comes with the installed Xcode decides.

## Compiler and language mode are two things

A 6.x compiler still builds in Swift 5 mode, where most data-race errors are warnings or silent. Swift 6 mode makes them errors. `// swift-tools-version: 6.0` or higher turns Swift 6 mode on for every target of a package. A target that is not ready can stay behind:

```swift
.target(name: "Legacy", swiftSettings: [.swiftLanguageMode(.v5)])
```

## Two settings that change the meaning of code

| Setting | Off | On |
|---|---|---|
| Default isolation (`.defaultIsolation(MainActor.self)`, from 6.2) | Code without an annotation belongs to no actor | It belongs to the main actor |
| `NonisolatedNonsendingByDefault` (upcoming feature, from 6.2) | A `nonisolated async` function leaves the caller's actor | It runs on the caller's actor |

What follows:

- With the second one on, marking a function `nonisolated async` no longer moves heavy work away from the main thread. Write `@concurrent` for that.
- With default isolation on the main actor, a plain model or parser is tied to the main actor too. Mark it `nonisolated` when other code needs it.
- A package does not inherit the application's settings. Moving code from one to the other can change where it runs.
- Do not assume what a new project has. Read the build settings.

## Moving to Swift 6

One target at a time. Start with the outermost one, usually the application: nothing depends on it, so a change there stays there.

1. Stay in Swift 5 mode and turn complete checking on. Fix the warnings.
2. Global variables come first: make them `let`, isolate them, or move them into a type.
3. Switch the target to Swift 6 mode.

`swift package migrate --to-feature <name>` rewrites code for one upcoming feature. Commit before you run it, and read the diff.

For a library that has not moved yet, `@preconcurrency import` is fine. Remove it once the library has.

## Sharing state without an actor

An actor makes every caller `async`. For a small piece of state that is read and written quickly, a lock is simpler. `Mutex` from the `Synchronization` module needs iOS 18 or macOS 15; for older systems use `OSAllocatedUnfairLock`. A type whose only mutable state is inside a `Mutex` can be `Sendable` without `@unchecked`.

Do not mix `DispatchSemaphore.wait()` with async code. It blocks a thread that the awaited work may need.

## Errors

Plain `throws` stays the default. Typed throws, `throws(ParseError)`, fits when the set of errors is closed and the caller handles each one, mostly inside one module. In a public API it is a promise you cannot widen later.

## Recent versions

- **6.4:** `defer` may contain `await`. A `Task {}` that can throw and whose result is not used now gives a warning: handle the error inside it, or keep the task. `withTaskCancellationShield` lets clean-up finish after a cancel.
- **6.3:** `Module::name` tells two equal names apart.
- **6.2:** the two settings above, `isolated deinit`, and `Task.immediate`.

## Packages

- `Package.resolved` counts only for the top-level package. Commit it for an application. When others depend on your package, their build ignores it.
- In CI, `--force-resolved-versions` makes a build fail instead of quietly taking other versions.
- Raising the tools version of a library shuts out users with an older compiler. Ask before you do it.

## Tests

Swift Testing runs tests in parallel. Tests that share a file, a database or a global variable need `@Suite(.serialized)`, or better, their own copy. It only orders the tests inside that suite.
