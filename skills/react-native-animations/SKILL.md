---
name: react-native-animations
description: Builds animations and touch gestures in React Native and Expo apps with Reanimated and Gesture Handler, so that they stay smooth while JavaScript is busy. Use it when you add or repair a swipe, drag, pinch, spring, fade or scroll effect in an app, or move the code to Reanimated 4 or Gesture Handler 3.
license: MIT
metadata:
  version: "1.0"
---

# Animations and gestures in React Native

An animation is smooth when the UI thread can draw it alone, without asking JavaScript.

1. **Look at the installed versions:**
   ```sh
   npm ls react-native-reanimated react-native-worklets react-native-gesture-handler
   ```
   Write for those. In an Expo project install with `npx expo install`; the newest on npm may not fit. The older `Gesture.Pan()` style still works in Gesture Handler 3, so follow the file you are in and convert nothing on the way. Before you raise a version, or see an error about worklets, read `references/versions.md`.
2. **Take the smallest tool:**

   | What moves | Use |
   |---|---|
   | An element comes, goes or changes place | `entering`, `exiting`, `layout` |
   | A style follows React state | a CSS transition on `Animated.View` (Reanimated 4) |
   | Something follows a finger or the scroll | a shared value and `useAnimatedStyle` |
   | One screen slides over another | the navigator, see the `react-native-navigation` skill |

3. **Tell React the result, not every frame:**
   ```tsx
   // Wrong: renders on every movement
   onUpdate: (e) => { scheduleOnRN(setX, e.translationX); }

   // Right
   const x = useSharedValue(0);
   const style = useAnimatedStyle(() => ({ transform: [{ translateX: x.value }] }));
   const pan = usePanGesture({
     onUpdate: (e) => { x.value = e.translationX; },
     onDeactivate: (e) => {
       if (!e.canceled && e.translationX > 120) scheduleOnRN(onArchive, id);
       x.value = withSpring(0);
     },
   });
   ```
   `scheduleOnRN` comes from `react-native-worklets`; Reanimated 3 has `runOnJS(fn)(arg)`. A function written inside the worklet crashes there; pass one from the component.
4. **Treat shared values with care.** Do not read or write them while rendering. Reading one in an effect or a press handler makes JavaScript wait for the UI thread. Give an object a new object instead of changing a field. With React Compiler use `get()` and `set()`.
5. **Animate `transform` and `opacity`** rather than `width`, `height`, `top` or `margin`, which recalculate the layout on every frame.
6. **Mark functions defined elsewhere.** A callback written in place runs on the UI thread by itself; one kept in a variable or `useCallback` needs `'worklet';` as its first line.
7. **Let scrolling and gestures agree.** Before you put a gesture in or around a list, or combine two, read `references/gestures.md`.
8. **Leave a way without movement.** With the phone's reduced motion setting on, animations jump to their end by default. Check that the screen still makes sense then, and offer a button for whatever a swipe does.

Judge smoothness in a release build on a slow Android phone.

Done when it follows the finger while JavaScript is kept busy, a cancelled gesture leaves nothing half done, and it works with reduced motion on both systems.
