---
name: kotlin-multiplatform
description: Works on code that Android, iOS and other targets share with Kotlin Multiplatform, keeps it safe to call from Swift, and keeps its Gradle setup building. Use it when you change a shared module or commonMain, add expect and actual, export something to Swift, or raise Kotlin, Gradle, the Android plugin or Xcode.
license: MIT
metadata:
  version: "1.0"
---

# Kotlin Multiplatform

Shared code has to hold on every target. What runs on Android can still end the iOS app, and an Android test will not tell you.

1. **See what is there:** Kotlin and plugin versions in `gradle/libs.versions.toml`, `./gradlew --version`, `xcodebuild -version`, the targets and source sets in the shared module, and how it reaches Xcode (direct integration, Swift package or CocoaPods).
2. **Change versions only as a set.** Kotlin, Gradle, the Android Gradle plugin and Xcode have to fit each other. Before you raise one, or if a build broke after that, read `references/build.md`.
3. **Put code as high as it can go,** in `commonMain` first. `java.*` and Android classes do not exist there. For something that differs by platform, take the first that fits:
   - a library that already covers all targets;
   - an interface in `commonMain`, with the implementation handed in by each app;
   - an `expect fun` with `actual` in each source set. Expected classes are still Beta.
4. **Declare what may be thrown** on every function that Swift calls. An exception that is not listed ends the iOS app; Swift cannot catch it.
   ```kotlin
   // Wrong: no network means a crash on iOS
   suspend fun loadOrders(): List<Order>

   // Right
   @Throws(OrdersUnavailable::class, CancellationException::class)
   suspend fun loadOrders(): List<Order>
   ```
   On a `suspend` function `CancellationException` has to be in the list. Often clearer: catch inside and return a result type.
5. **Look at it from Swift.** Before you add or change something that Swift sees, above all a `Flow`, a sealed class, an enum or default arguments, read `references/swift-side.md`. A renamed Kotlin function breaks the Swift code without an error in Gradle.
6. **Give an iOS app one Kotlin framework.** With two, each brings its own copy of the shared libraries, and state in one is not seen by the other. Collect the modules in one that exports them.
7. **Check every target,** with the real module and task names (`./gradlew tasks --all`):
   ```sh
   ./gradlew :shared:testAndroidHostTest :shared:iosSimulatorArm64Test
   ```
   Then build both apps, the iOS one in Xcode or with `xcodebuild`.

Traps:
- Files in a test folder that the build no longer knows are skipped without a word. Compare the number of tests before and after a change to the build.
- Xcode may show an old framework after a Kotlin change: clean the build folder before you look for a bug.

Without a Mac, say plainly that iOS was not built.

Done when both apps build, the tests ran on Android and on an iOS target, and errors reach Swift as errors.
