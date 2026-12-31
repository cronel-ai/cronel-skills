# Versions and the Android part

Checked on 31 December 2026 with Kotlin 2.5.0. For a newer Kotlin, look at the table in the official compatibility guide for multiplatform; this copy ages.

## What fits together

| Kotlin | Gradle | Android Gradle plugin | Xcode |
|---|---|---|---|
| 2.5.0 | 8.14 – 9.8.1 | 8.8.2 – 9.4.1 | 27.0 |
| 2.4.20 – 2.4.21 | 7.6.3 – 9.7.0 | 8.5.2 – 9.3.1 | 26.4 |
| 2.4.0 – 2.4.10 | 7.6.3 – 9.5.0 | 8.5.2 – 9.1.0 | 26.4 |
| 2.3.20 – 2.3.21 | 7.6.3 – 9.3.0 | 8.2.2 – 9.0.0 | 26.0 |

A newer tool than the table names may work, but nobody has promised it. The Compose compiler plugin has the same version as Kotlin. Libraries built with KSP or a compiler plugin have to support the new Kotlin too; look before you raise it.

Kotlin 2.5.0 also: wants JDK 17, refuses the targets `watchosArm32`, `macosX64`, `tvosX64` and `watchosX64`, and builds Apple targets only on a Mac with Apple silicon.

## Android Gradle plugin 9

From version 9 on, `com.android.application` and `com.android.library` no longer work in the same module as the multiplatform plugin. Two moves follow.

**1. The Android app gets a module of its own**, such as `androidApp`: the activity, the manifest with the launcher entry, `applicationId`, version numbers, signing. `actual` declarations stay in the shared module. The app must keep its `applicationId` and signing, or the store sees another app.

**2. The shared module takes the plugin made for it:**

```kotlin
plugins {
    alias(libs.plugins.kotlinMultiplatform)
    id("com.android.kotlin.multiplatform.library")
}
kotlin {
    android {                       // androidLibrary { } below plugin 8.12
        namespace = "com.example.shared"
        compileSdk = 36
        minSdk = 26
        androidResources { enable = true }
        withHostTest { }
        withDeviceTest { }
    }
}
```

What changes with it:

- **Folders:** `androidUnitTest` becomes `androidHostTest`, `androidInstrumentedTest` becomes `androidDeviceTest`. Files left in the old folders are not run, and nothing complains.
- **Tests are off until you switch them on** with the two `with…` lines.
- **There is one variant.** No debug and release, no flavors, no `BuildConfig`. Move those to the app module. `debugImplementation(tooling)` becomes `androidRuntimeClasspath(tooling)`.
- **Java files** need `withJava()`.
- **Keep rules** for R8 reach the app only with `optimization.consumerKeepRules.publish = true`. Without them the release build can crash while debug works.
- `androidTarget { }` still works but warns: rename it.
- In the app module drop `org.jetbrains.kotlin.android`; version 9 has Kotlin built in.

`android.enableLegacyVariantApi=true` in `gradle.properties` buys time. Version 10 of the plugin removes it.

## Order for a larger jump

1. Commit, and note how many tests run per target.
2. Split off the Android app while still on the old plugin. Build and run.
3. Change the shared module to the new plugin. Build, run, count the tests.
4. Raise the Android plugin and Gradle together, then Kotlin with its compiler plugins.
5. Build the iOS app after every step. Xcode needs a clean build folder after a new Kotlin version.

One step per commit, so that a break points to its cause.

## Swift packages as dependencies

Kotlin 2.5.0 can take in Swift packages with `swiftPMDependencies { }` instead of CocoaPods. The release notes call it Beta, its own page still says Alpha. It sees only what is visible to Objective-C, so a library written purely in Swift stays out of reach. The first time, link it to the Xcode project:

```sh
XCODEPROJ_PATH='iosApp/iosApp.xcodeproj' ./gradlew :shared:integrateLinkagePackage
```

Commit the generated package and `.swiftpm-locks`. If CocoaPods works in the project, there is no hurry; ask before you replace it.
