# What Swift sees

Checked with Kotlin 2.5.0. First find out which bridge the project uses; the rules differ.

| You find | Bridge |
|---|---|
| `binaries.framework { }`, `embedAndSignAppleFrameworkForXcode` | Objective-C header, the usual one |
| the plugin `co.touchlab.skie` or `com.rickclephas.kmp.nativecoroutines` | the same, with help for flows and more |
| `export { swift { } }` (before 2.5.0 `swiftExport { }`), `embedSwiftExportForXcode` | Swift export, Beta |

Keep what the project has. A change of bridge means touching every Swift call, so it is a task of its own.

## Through the Objective-C header

| Kotlin | In Swift | What to do |
|---|---|---|
| `suspend fun` | `async` function | declare `@Throws`; test that cancelling works |
| `Flow<Order>` | a collector whose values are `Any?`; cancelling the task does not stop it | use the project's library, or offer a function with a callback and a way to close it |
| `enum class` | a class; `switch` needs a `default` | keep the `default`, but make it loud in debug builds |
| sealed class | separate classes, no complete `switch` | the same |
| default arguments | gone, every argument is required | add a second function without them |
| `Int?`, or `Int` inside a function type | a box, `KotlinInt` | unpack in one place in Swift |
| exception | an error if listed in `@Throws`, otherwise the app ends | see step 4 of the skill |

The other way round: an error thrown by Swift does not arrive in Kotlin as an exception. If Swift implements a Kotlin interface, let the function return a result.

Keep the surface small. What is `internal` in Kotlin does not appear in Swift, makes the framework smaller, and may change without breaking anyone. A thin layer for iOS in `iosMain` is often better than bending `commonMain` to Swift.

## Swift export

It turns Kotlin into Swift modules without the detour: flows become `AsyncSequence`, sealed types can be switched over completely, `Int?` stays an optional. Conditions with Kotlin 2.5.0:

- the app supports iOS 18 or newer;
- only Swift code calls it, not Objective-C;
- packages taken in with `swiftPMDependencies` do not work when it generates a Swift package.

Both bridges may be set up in one Gradle module. Do not link both into the same Xcode target: that puts two Kotlin runtimes into the app.

## Threads

- A function called from Swift runs on the thread that calls it. Move heavy work inside Kotlin with `withContext(Dispatchers.Default)`, so that no caller has to remember it.
- Values that a view shows must arrive on the main thread. Collect them in a `@MainActor` class on the Swift side and test it with a slow answer.
- Objects shared between Kotlin and Swift that point at each other can stay in memory for good. Hold the callback `weak` in Swift, and close what you opened when the screen goes.

## After a change that Swift sees

1. Build the framework: `./gradlew :shared:linkDebugFrameworkIosSimulatorArm64`.
2. Compare the generated header, or the generated Swift files, with the version before. A parameter such as `param_` means that two functions look the same to Objective-C; use different parameter names, or `@ObjCName`.
3. Build the app and use the changed screen, once with the network off. That is where missing `@Throws` shows.
