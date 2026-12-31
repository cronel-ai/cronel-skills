Current on 2026-12-31: Reanimated 4.9.0, react-native-worklets 0.15, Gesture Handler 3.5.2; Expo SDK 58 brings 4.7.1, 0.13.3 and 3.3. Which tool to choose for what, the button next to every swipe, and testing on a slow Android phone are our judgement.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Fitting versions of Reanimated, worklets and React Native | https://docs.swmansion.com/react-native-reanimated/docs/guides/compatibility/ | 4.9 | 2026-12-31 |
| Versions that Expo SDK 58 installs | https://github.com/expo/expo/blob/sdk-58/packages/expo/bundledNativeModules.json | SDK 58 | 2026-12-31 |
| New Architecture only, plugin, renamed functions, springs, removed functions, bottom sheet 5.1.8, version 3 not maintained | https://docs.swmansion.com/react-native-reanimated/docs/guides/migration-from-3.x/, https://docs.swmansion.com/react-native-reanimated/docs/guides/performance/ | 4.x | 2026-12-31 |
| A function given to `scheduleOnRN` must come from the component or the file | https://docs.swmansion.com/react-native-worklets/docs/threading/scheduleOnRN/ | 0.15 | 2026-12-31 |
| The plugin comes last; `babel-preset-expo` sets it up by itself | https://docs.swmansion.com/react-native-reanimated/docs/fundamentals/getting-started/, https://docs.expo.dev/versions/v58.0.0/sdk/reanimated/ | 4.9, SDK 58 | 2026-12-31 |
| The message about a mismatch between JavaScript and native part | https://docs.swmansion.com/react-native-reanimated/docs/guides/troubleshooting/ | 4.9 | 2026-12-31 |
| Shared values: not during render, reading waits for the UI thread, `get` and `set` with React Compiler, new objects | https://docs.swmansion.com/react-native-reanimated/docs/core/useSharedValue/ | 4.9 | 2026-12-31 |
| `transform` and `opacity` cost less than layout properties; feature flags; development against release | https://docs.swmansion.com/react-native-reanimated/docs/guides/performance/ | 4.9 | 2026-12-31 |
| CSS transitions follow changes between renders | https://docs.swmansion.com/react-native-reanimated/docs/css-transitions/transition-property/ | 4.x | 2026-12-31 |
| Animations for coming, going and changing place | https://docs.swmansion.com/react-native-reanimated/docs/layout-animations/entering-exiting-animations/ | 4.9 | 2026-12-31 |
| Reduced motion is followed by default | https://docs.swmansion.com/react-native-reanimated/docs/guides/accessibility/ | 4.9 | 2026-12-31 |
| Which callbacks become worklets by themselves | https://docs.swmansion.com/react-native-gesture-handler/docs/fundamentals/reanimated-interactions | 3.5 | 2026-12-31 |
| Hooks, renamed callbacks, `canceled`, relations, old API still there, SVG and reordering | https://docs.swmansion.com/react-native-gesture-handler/docs/guides/upgrading-to-3, https://docs.swmansion.com/react-native-gesture-handler/docs/core-components/gesture-detectors | 3.5 | 2026-12-31 |
| Gestures with lists: offsets, `block`, native gesture, pinch | https://docs.swmansion.com/react-native-gesture-handler/docs/guides/gestures-and-scrollview | 3.5 | 2026-12-31 |
| Root view and `flex: 1` | https://docs.swmansion.com/react-native-gesture-handler/docs/core-components/root-view | 3.5 | 2026-12-31 |
| Tests | https://docs.swmansion.com/react-native-gesture-handler/docs/guides/testing, https://docs.swmansion.com/react-native-reanimated/docs/guides/testing/ | 3.5 and 4.9 | 2026-12-31 |
| Dragging needs another way as well | https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html | WCAG 2.2 | 2026-12-31 |
