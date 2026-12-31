# Versions and moving up

Checked on 31 December 2026: Reanimated 4.9.0, Gesture Handler 3.5.2.

## What fits together

Reanimated 4 runs only on the New Architecture. An app on the old one stays with version 3, which gets no more updates, until it has moved.

Since version 4 the worklets live in a package of their own, and its version must fit:

| Reanimated | `react-native-worklets` |
|---|---|
| 4.9 | 0.15 |
| 4.8 | 0.14 |
| 4.7 | 0.13 |
| 4.6 | 0.12 |

Reanimated's compatibility page also lists which React Native versions each one supports. Expo SDK 58 brings 4.7.1 with 0.13.3 and Gesture Handler 3.3, so let `npx expo install` choose.

Both packages contain native code. After a change: install, pods, build the app anew, and start the bundler once with a cleared cache. "Mismatch between JavaScript part and native part" means that one of these steps is missing.

## From Reanimated 3 to 4

Do this as its own change. Most code goes on working; these points need a hand:

- `babel.config.js`: `react-native-worklets/plugin` instead of `react-native-reanimated/plugin`, still the last entry. With `babel-preset-expo` add nothing: the preset sets it up.
- Renamed, and the arguments moved:

  | Before | Now, from `react-native-worklets` |
  |---|---|
  | `runOnJS(fn)(a)` | `scheduleOnRN(fn, a)` |
  | `runOnUI(fn)(a)` | `scheduleOnUI(fn, a)` |
  | `executeOnUIRuntimeSync(fn)(a)` | `runOnUISync(fn, a)` |

  The old names still work in 4.9 with a warning. `scheduleOnRN(fn)(a)` is the typical slip: `fn` runs without its argument.
- **Springs feel different.** The defaults changed, and `duration` now means the time it seems to take; it really takes one and a half times as long. Divide old durations by 1.5. For the old defaults import `Reanimated3DefaultSpringConfig` or `Reanimated3DefaultSpringConfigWithDuration`. Drop `restDisplacementThreshold` and `restSpeedThreshold`. Look at every spring on a phone: no test notices this.
- Gone: `useAnimatedGestureHandler` (use the gesture API), `useWorkletCallback` (use `useCallback` with `'worklet';`), `combineTransition`.
- `useScrollViewOffset` is now `useScrollOffset`. `useAnimatedKeyboard` is deprecated in favour of `react-native-keyboard-controller`.
- Bottom sheet from `@gorhom/bottom-sheet`: 5.1.8 or newer.

## From Gesture Handler 2 to 3

Existing `Gesture.Pan()` code goes on working, so there is no need to convert everything. What can break at once:

- shapes in an SVG and rows that change place while held (see `gestures.md`);
- `ReanimatedSwipeable`: `dragOffsetFromRight` now takes negative values;
- types such as `PanGesture` now belong to the hooks; the old ones begin with `Legacy`.

When you do convert a file, convert it whole:

| Version 2 | Hooks |
|---|---|
| `onStart` | `onActivate` |
| `onEnd((e, success) => …)` | `onDeactivate((e) => …)` with `e.canceled`, the opposite |
| `onChange` | `onUpdate`, which has `changeX` and the like |
| `simultaneousWithExternalGesture` | `simultaneousWith` |
| `requireExternalGestureToFail` | `requireToFail` |
| `blocksExternalGesture` | `block` |

## When it stutters after moving up

First compare release builds; development builds mislead. Then read the performance page of the installed Reanimated version: it names feature flags for known slowdowns with many animated views or while scrolling. Switch on one at a time and measure, because some change how touches are found.
