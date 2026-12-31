| Claim | Source | Version | Checked |
|---|---|---|---|
| Expo SDK and React Native pairs; SDK 58 targets API 36, compiles with 37 | https://docs.expo.dev/versions/latest/ | SDK 58 | 2026-12-31 |
| Upgrade one Expo SDK at a time; `expo install --fix`, `expo-doctor`, regenerate native folders | https://docs.expo.dev/workflow/upgrading-expo-sdk-walkthrough/ and https://expo.dev/changelog/sdk-58 | SDK 58 | 2026-12-31 |
| Upgrade Helper, all template files | https://reactnative.dev/docs/upgrading | 0.89 | 2026-12-31 |
| 0.81 and SDK 54 are the last with the old architecture; the switch is ignored from 0.82 | https://reactnative.dev/blog/2025/10/08/react-native-0.82 | 0.82 | 2026-12-31 |
| 0.81: `SafeAreaView` deprecated, predictive back on, JavaScriptCore moved out | https://reactnative.dev/blog/2025/08/12/react-native-0.81 | 0.81 | 2026-12-31 |
| 0.84: Hermes V1 default, precompiled iOS binaries by default | https://reactnative.dev/blog/2026/02/11/react-native-0.84 | 0.84 | 2026-12-31 |
| 0.85: Jest preset package, `absoluteFillObject` removed | https://reactnative.dev/blog/2026/04/07/react-native-0.85 | 0.85 | 2026-12-31 |
| 0.87: strict types, opt-out through 0.88, removals, Node 22.13, AGP 9 flags, Kotlin 2.0 | https://reactnative.dev/blog/2026/08/11/react-native-0.87 | 0.87 | 2026-12-31 |
| 0.88: event dispatch, SceneDelegate, single scene, no breaking changes for apps (also 0.83 and 0.86) | https://reactnative.dev/blog/2026/10/16/react-native-0.88, https://reactnative.dev/blog/2025/12/10/react-native-0.83 and https://reactnative.dev/blog/2026/06/11/react-native-0.86 | 0.88 | 2026-12-31 |
| 0.89: SwiftPM default for new projects, removals, `constantsToExport`, JNI codegen, Metro 0.88 `exports`, CLI plugin, Kotlin | https://reactnative.dev/blog/2026/12/09/react-native-0.89 | 0.89 | 2026-12-31 |
| Imports from the package root (`codegenNativeComponent`) | https://reactnative.dev/docs/strict-typescript-api | 0.89 | 2026-12-31 |
| Apps built with the SDK after iOS 26 need the scene life cycle, otherwise they do not launch | https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle | Xcode 27 | 2026-12-31 |
| Template: `targetSdkVersion` 37, Gradle flags, `SceneDelegate.swift`, CLI plugin in `devDependencies` | https://github.com/react-native-community/template/tree/0.89-stable | 0.89 | 2026-12-31 |
| Reanimated 4.9.0: React Native 0.87 to 0.89, Worklets 0.15.x | https://registry.npmjs.org/react-native-reanimated | 4.9.0 | 2026-12-31 |
| SDK 56: Router without React Navigation, Expo `fetch`, iOS 16.4, Xcode 26.4 | https://expo.dev/changelog/sdk-56 and https://docs.expo.dev/router/migrate/sdk-55-to-56/ | SDK 56 | 2026-12-31 |
| SDK 57: memory fault fixed in 57.0.9 | https://expo.dev/changelog/sdk-57 | SDK 57 | 2026-12-31 |
| SDK 58: `File.write()` asynchronous, R8 on, Router tests asynchronous | https://expo.dev/changelog/sdk-58 and https://docs.expo.dev/router/migrate/sdk-57-to-58/ | SDK 58 | 2026-12-31 |
| SDK 59 beta: deprecated and removed packages | https://expo.dev/changelog/sdk-59-beta | SDK 59 beta | 2026-12-31 |
| Target 36: no opt-out of edge-to-edge, `onBackPressed` not called, orientation limits ignored on large screens | https://developer.android.com/about/versions/16/behavior-changes-16 | API 36 | 2026-12-31 |
| Target 37: local network permission, `static final` fields | https://developer.android.com/about/versions/17/behavior-changes-17 | API 37 | 2026-12-31 |
| Google Play requires target 36 since 31 August 2026 | https://support.google.com/googleplay/android-developer/answer/11926878 | current | 2026-12-31 |
| Runtime version keeps updates away from builds they do not fit | https://docs.expo.dev/eas-update/runtime-versions/ | current | 2026-12-31 |
| Difference between two templates as text, with binary blocks | https://github.com/react-native-community/rn-diff-purge/tree/diffs/diffs | 0.88.0 to 0.89.1, 0.86.0 to 0.89.1 | 2026-12-31 |
| The wrapper task has to run a second time to renew all wrapper files | https://docs.gradle.org/current/userguide/gradle_wrapper.html#sec:upgrading_wrapper | Gradle 9.9 | 2026-12-31 |
