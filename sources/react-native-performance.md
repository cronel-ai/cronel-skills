| Claim | Source | Version | Checked |
|---|---|---|---|
| Measure performance in release builds; `console.*` is a cost in bundled apps, libraries included | https://reactnative.dev/docs/performance | 0.89 | 2026-12-31 |
| Scrolling runs on the main thread and goes on while JavaScript is blocked | https://reactnative.dev/docs/performance | 0.89 | 2026-12-31 |
| Animate `scale` instead of the size of an image | https://reactnative.dev/docs/performance | 0.89 | 2026-12-31 |
| Since 0.82 the New Architecture cannot be turned off | https://reactnative.dev/blog/2025/10/08/react-native-0.82 | 0.82 | 2026-12-31 |
| `InteractionManager` removed, use `requestIdleCallback` | https://reactnative.dev/blog/2026/08/11/react-native-0.87 | 0.87 | 2026-12-31 |
| Hermes V1 is the default engine since 0.84 | https://reactnative.dev/blog/2026/02/11/react-native-0.84 | 0.84 | 2026-12-31 |
| Hermes V1 used far more memory with Worklets or Reanimated; fixed in 0.86.2 (expo 57.0.9) | https://expo.dev/changelog/sdk-57 and https://expo.dev/changelog/sdk-56 | SDK 56, 57 | 2026-12-31 |
| The native driver animates layout properties since the Shared Animation Backend became the default | https://reactnative.dev/blog/2026/12/09/react-native-0.89 | 0.89 | 2026-12-31 |
| `--mode release` / `--mode Release` | https://github.com/react-native-community/cli/tree/main/packages | cli main | 2026-12-31 |
| `--variant release`, `--configuration Release` | https://docs.expo.dev/more/expo-cli/ | SDK 58 | 2026-12-31 |
| Android traces: UI thread and JavaScript thread, Android Studio profiler | https://reactnative.dev/docs/profiling | 0.89 | 2026-12-31 |
| React Compiler must be the first Babel plugin; "Memo ✨" badge | https://react.dev/learn/react-compiler/installation | 1.0 | 2026-12-31 |
| `experiments.reactCompiler` | https://docs.expo.dev/guides/react-compiler/ | SDK 58 | 2026-12-31 |
| Shared values: `get` and `set` with the React Compiler | https://docs.swmansion.com/react-native-reanimated/docs/core/useSharedValue | 4.9 | 2026-12-31 |
| FlashList 2: New Architecture only, removed props, `masonry`, `FlashListRef`, `maintainVisibleContentPosition` on by default | https://shopify.github.io/flash-list/docs/v2-migration | 2.3.3 | 2026-12-31 |
| FlashList: no `key` in rows, `useMappingHelper`, `getItemType`, stable props, slower in development | https://shopify.github.io/flash-list/docs/fundamentals/performance | 2.3.3 | 2026-12-31 |
| `useRecyclingState` | https://shopify.github.io/flash-list/docs/recycling and https://shopify.github.io/flash-list/docs/usage | 2.3.3 | 2026-12-31 |
| `FlatList` defaults; `removeClippedSubviews` does not free memory | https://reactnative.dev/docs/optimizing-flatlist-configuration | 0.89 | 2026-12-31 |
| `adb shell am start -S -W` prints the time to the first frame, not to full content | https://developer.android.com/topic/performance/vitals/launch-time | current | 2026-12-31 |
| `require` calls are made lazy by the React Native CLI, `import` is not; Hermes bytecode is read on demand | https://reactnative.dev/docs/optimizing-javascript-loading | 0.89 | 2026-12-31 |
| Native production builds of Expo Router load routes synchronously | https://docs.expo.dev/router/migrate/sdk-57-to-58/ | SDK 58 | 2026-12-31 |
| Options of the `bundle` command | https://github.com/react/react-native/blob/v0.89.1/packages/community-cli-plugin/README.md | 0.89.1 | 2026-12-31 |
| Expo Atlas commands | https://docs.expo.dev/guides/analyzing-bundles/ | SDK 58 | 2026-12-31 |
| R8 on by default in the Expo template | https://expo.dev/changelog/sdk-58 | SDK 58 | 2026-12-31 |
| `enableProguardInReleaseBuilds = false` in the community template | https://github.com/react-native-community/template/blob/0.89-stable/template/android/app/build.gradle | 0.89 | 2026-12-31 |
| Reading a shared value on the JavaScript thread blocks it until the UI thread answers | https://docs.swmansion.com/react-native-reanimated/docs/guides/performance/ and https://docs.swmansion.com/react-native-reanimated/docs/core/useSharedValue/ | 4.9 | 2026-12-31 |
