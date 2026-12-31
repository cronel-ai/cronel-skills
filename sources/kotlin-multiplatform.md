Current on 2026-12-31: Kotlin 2.5.0, Android Gradle plugin 9.5.3, Gradle 9.8.1, Xcode 27. The order in which to choose between library, interface and `expect`, the order of the steps for a larger jump, the small surface towards Swift, and the advice on threads are our judgement. On taking in Swift packages the two official pages differ: the release notes say Beta, the feature's own page says Alpha.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Versions of Kotlin, Gradle, Android plugin and Xcode that fit | https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html | 2.3.20 to 2.5.0 | 2026-12-31 |
| JDK 17, refused targets, Apple silicon only, `androidTarget` warns, Swift package import is Beta | https://kotlinlang.org/docs/whatsnew25.html | 2.5.0 | 2026-12-31 |
| The Android app needs its own module from plugin 9 on; what stays in the shared module; `enableLegacyVariantApi` | https://kotlinlang.org/docs/multiplatform/multiplatform-project-agp-9-migration.html | plugin 9 | 2026-12-31 |
| Plugin for shared modules: block names, one variant, tests to switch on, renamed folders, Java, keep rules | https://developer.android.com/kotlin/multiplatform/plugin | plugin 8.10 and newer | 2026-12-31 |
| Library first; interfaces or `expect` and `actual` | https://kotlinlang.org/docs/multiplatform/multiplatform-connect-to-apis.html | 2.5.0 | 2026-12-31 |
| Expected classes are Beta | https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html | 2.5.0 | 2026-12-31 |
| Exceptions not listed in `@Throws` end the program; Swift errors do not become exceptions; enums, boxes, `suspend` | https://kotlinlang.org/docs/native-objc-interop.html | 2.5.0 | 2026-12-31 |
| `@Throws` on `suspend` must list `CancellationException` | https://github.com/JetBrains/kotlin/blob/v2.5.0/compiler/fir/checkers/checkers.native/src/org/jetbrains/kotlin/fir/analysis/diagnostics/native/FirNativeErrorsDefaultMessages.kt | 2.5.0 | 2026-12-31 |
| Flows lose their type and are not cancelled | https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/coroutines/Flows.md | read on the day | 2026-12-31 |
| Default arguments are lost; parameters of overloads get a `_` | https://github.com/kotlin-hands-on/kotlin-swift-interopedia/tree/main/docs/moreaboutfunctions | read on the day | 2026-12-31 |
| One framework per iOS app | https://kotlinlang.org/docs/multiplatform/multiplatform-project-module-configurations.html | 2.5.0 | 2026-12-31 |
| Swift export: Beta, iOS 18, only from Swift, not both in one target | https://kotlinlang.org/docs/native-swift-export.html, https://kotlinlang.org/docs/native-swift-export-setup.html | 2.5.0 | 2026-12-31 |
| Swift packages as dependencies | https://kotlinlang.org/docs/multiplatform/multiplatform-spm-import.html | 2.5.0 | 2026-12-31 |
| Test tasks per target | https://kotlinlang.org/docs/multiplatform/multiplatform-run-tests.html | 2.5.0 | 2026-12-31 |
| Objects held by both sides | https://kotlinlang.org/docs/native-arc-integration.html | 2.5.0 | 2026-12-31 |
