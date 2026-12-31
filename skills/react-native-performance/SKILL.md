---
name: react-native-performance
description: Finds why a React Native app is slow, heavy or drops frames, starting from a number measured on a release build. Use it when a screen stutters, a list shows blank rows, the app starts slowly, or the bundle or the memory grows.
license: MIT
metadata:
  version: "1.1"
---

# React Native performance

A development build runs different JavaScript and can even turn a comparison around. Measure a release build, change one thing, measure again.

1. **Read the installed versions** of `react-native`, `expo`, `react-native-reanimated` and the list library. Much advice is older than the current architecture:
   - Since 0.82 there is only the New Architecture. Skip tips about the bridge or `newArchEnabled`.
   - `InteractionManager` is gone since 0.87. Use `requestIdleCallback`.
   - Memory far too high with Reanimated or Worklets before 0.86.2: a known fault of Hermes V1, the default engine since 0.84. Upgrade before you tune.
2. **Build for release** and use the slowest phone you support:
   ```sh
   npx react-native run-android --mode release   # iOS: run-ios --mode Release
   npx expo run:android --variant release        # iOS: run:ios --configuration Release
   ```
   Repeat the same action five times and keep the median.
3. **Find the late thread.**

   | What you see | Late thread | Where to look |
   |---|---|---|
   | Scrolling is smooth, taps answer late, animations freeze | JavaScript | renders, large JSON, work in `onScroll` |
   | Scrolling itself stutters | UI | too many views, big images, shadows, native code |
   | Blank rows, then content | JavaScript, in a list | `references/lists.md` |
   | Slow first screen, large app, rising memory | none | `references/startup-and-memory.md` |

   On Android, record a system trace of a profileable build in Android Studio. On iOS, use Instruments.
4. **Look for the React Compiler** before you touch `useMemo` or `useCallback`: `experiments.reactCompiler` in the Expo config, or `babel-plugin-react-compiler`, which has to come first in the Babel plugins.
   - On: do not add memoization by hand. Find components without the "Memo ✨" badge in React DevTools and fix what made the compiler skip them. Read shared values with `sv.get()` and write with `sv.set()`, not `.value`.
   - Off: memoize only what the profile shows.
5. **Fix one cause and measure again** on the same phone, with the same data and the same build type. If the number did not move, take the change out.

Traps:

- `useNativeDriver: true` works by default for layout properties such as `height` only since 0.89. Before that, animate `transform` and `opacity`.
- Reading a shared value in an effect or a handler makes the JavaScript thread wait for the UI thread. Read it in an animated style or a worklet.
- To zoom an image, animate `scale`, not its width and height.
- `console.*` calls also run in release builds, including those of libraries.
- A faster simulator proves nothing about a cheap Android phone.

Done when you can show the number before and after, with the phone, the build type and the data you used.
