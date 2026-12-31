| Claim | Source | Version | Checked |
|---|---|---|---|
| Compose 1.13, BOM 2026.11.01, Kotlin 2.2, `compileSdk` 37.1; `computedStateOf`; deprecated text fields, Material 2 and ConstraintLayout | https://developer.android.com/blog/posts/jetpack-compose-november-2026-release | 1.13 | 2026-12-31 |
| Strong skipping is the default from Kotlin 2.0.20; comparison with `===` or `equals`; lambdas; cost of `@Immutable` with collections | https://developer.android.com/develop/ui/compose/performance/stability/strongskipping | current | 2026-12-31 |
| Life of `remember`, `retain`, `rememberSaveable`; `@DoNotRetain`; Compose 1.10 | https://developer.android.com/develop/ui/compose/state-lifespans | 1.10 and newer | 2026-12-31 |
| Saved state is limited in size and can throw `TransactionTooLarge`; `StateRestorationTester` | https://developer.android.com/develop/ui/compose/state-saving | current | 2026-12-31 |
| Swiping an app away is not a system-initiated end of the process | https://developer.android.com/topic/libraries/architecture/saving-states | current | 2026-12-31 |
| Effects: keys, `rememberUpdatedState`, `onDispose`, `snapshotFlow` | https://developer.android.com/develop/ui/compose/side-effects | current | 2026-12-31 |
| `collectAsStateWithLifecycle`, `LifecycleStartEffect`, `LifecycleResumeEffect` | https://developer.android.com/topic/libraries/architecture/compose | current | 2026-12-31 |
| Keys, deferred reads, backwards writes, derived state, release build with R8, Baseline Profiles | https://developer.android.com/develop/ui/compose/performance/bestpractices | current | 2026-12-31 |
| Lazy lists: `contentType`, key type, no nested scrolling, no rows of size 0 | https://developer.android.com/develop/ui/compose/lists | current | 2026-12-31 |
| `reportsDestination`, stability configuration file | https://developer.android.com/develop/ui/compose/performance/stability/diagnose and https://developer.android.com/develop/ui/compose/performance/stability/fix | current | 2026-12-31 |
| Recomposition counts in the Layout Inspector are not a measure of speed | https://developer.android.com/develop/ui/compose/performance/tooling | current | 2026-12-31 |
| State form of text fields; `maxLengthTrim` and `maxLengthReject` instead of `maxLength` | https://developer.android.com/develop/ui/compose/text/migrate-state-based and https://github.com/androidx/androidx/blob/androidx-main/compose/foundation/foundation/src/commonMain/kotlin/androidx/compose/foundation/text/input/InputTransformation.kt | current | 2026-12-31 |
| `am kill` ends only processes that are safe to end | https://developer.android.com/tools/adb | current | 2026-12-31 |
| Target 36: no opt-out of drawing behind the system bars | https://developer.android.com/about/versions/16/behavior-changes-16 | API 36 | 2026-12-31 |
| `enableEdgeToEdge`, `adjustResize` in the manifest | https://developer.android.com/develop/ui/compose/system/setup-e2e | current | 2026-12-31 |
| `Scaffold` hands over the padding and does not apply or consume it; Material 3 bars handle their insets, Material 2 has `windowInsets` from 1.6.0 | https://developer.android.com/develop/ui/compose/system/material-insets | current | 2026-12-31 |
| Padding modifiers consume for nested content; `consumeWindowInsets` for the rest; `imePadding` makes a list smaller. The order with `verticalScroll` follows from the order of modifiers | https://developer.android.com/develop/ui/compose/system/insets-ui | current | 2026-12-31 |
| `safeDrawing` contains bars, cutout and keyboard | https://github.com/androidx/androidx/blob/androidx-main/compose/foundation/foundation-layout/src/androidMain/kotlin/androidx/compose/foundation/layout/WindowInsets.android.kt | main | 2026-12-31 |
| The content of `NavigationSuiteScaffold` gets no padding parameter | https://github.com/androidx/androidx/blob/androidx-main/compose/material3/material3-adaptive-navigation-suite/src/commonMain/kotlin/androidx/compose/material3/adaptive/navigationsuite/NavigationSuiteScaffold.kt | main | 2026-12-31 |
| `onVisibilityChanged`, its two limits, its place before `padding` | https://developer.android.com/develop/ui/compose/layouts/visibility-modifiers | 1.9 and newer | 2026-12-31 |
| Lazy lists compose rows before they are visible | https://developer.android.com/develop/ui/compose/lists | current | 2026-12-31 |
| Rows prepared ahead are composed and applied before they are shown, so their effects can start | https://github.com/androidx/androidx/blob/androidx-main/compose/foundation/foundation/src/commonMain/kotlin/androidx/compose/foundation/lazy/layout/LazyLayoutPrefetchState.kt | main | 2026-12-31 |
