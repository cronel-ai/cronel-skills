# Gestures that meet

Checked with Gesture Handler 3.5. Names of version 2 stand in brackets.

## The basics that are often missing

- One `GestureHandlerRootView` around the app. If you give it a style, include `flex: 1`, or the app shows nothing. Gestures under different roots cannot know of each other.
- One gesture object belongs to one `GestureDetector`. For two views, call the hook twice.
- `onDeactivate` (`onEnd`) also runs when the gesture was cancelled. Version 3 says so with `event.canceled`; version 2 passes a second argument `success`, which means the opposite.
- Do not mix hooks and `Gesture.…()` in one relation, and do not nest detectors of the two kinds.

## Two gestures on one view

| Wanted | Hook | Version 2 |
|---|---|---|
| Both at once, such as pinch and rotate | `useSimultaneousGestures(a, b)` | `Gesture.Simultaneous` |
| The first to start wins | `useCompetingGestures(a, b)` | `Gesture.Race` |
| Double tap before single tap | `useExclusiveGestures(double, single)` | `Gesture.Exclusive` |

## A list with rows that swipe

The list and the row want the same finger. Give the list a gesture too, and let the row go first only for sideways movement:

```tsx
const scroll = useNativeGesture({});
// <GestureDetector gesture={scroll}><FlashList … /></GestureDetector>

const swipe = usePanGesture({
  activeOffsetX: [-20, 20],   // becomes active after sideways movement
  failOffsetY: [-10, 10],     // gives up quickly when the finger goes up or down
  block: scroll,              // the list waits until swipe is decided
  onUpdate: (e) => { x.value = e.translationX; },
});
```

Without `failOffsetY` the list feels stuck, because it waits for the row.

`ScrollView` and `FlatList` from `react-native-gesture-handler` already carry such a gesture. Use either these or your own detector around the list, never both. For lists of other libraries and for `Animated.ScrollView`, use the detector.

For a plain "swipe to show buttons", take the `ReanimatedSwipeable` that Gesture Handler ships before you build your own.

## A card that drags and holds a list

Here the list should usually win. Do not make the outer gesture wait for the list with `requireToFail`: the list's gesture does not fail while the finger is down, so the card would never move. Give the outer gesture offsets that fail fast in the direction of the list, and wrap the list in `useNativeGesture`:

```tsx
const drag = usePanGesture({
  activeOffsetY: [-10, 10],
  failOffsetX: [-10, 10],     // the list inside scrolls sideways
});
```

## Pinch inside a list

A pinch begins with one finger, which the list takes. Let both run (`simultaneousWith: scroll`), and pass a shared value as `enabled` to the list's gesture. Set it to `false` in the pinch's `onBegin` and back to `true` in `onFinalize`, not in `onDeactivate`, which does not run if the pinch never became active.

## Dragging to reorder

In version 3 the detector is a real native view. If the held row gets another place in the tree, the gesture is cancelled. Put `InterceptingGestureDetector` around the list and `VirtualGestureDetector` on each row. The same pair is needed for shapes inside an SVG.

## Android and iOS

Try each combination on both. The systems share out touches differently, and a gesture that works on one may never start on the other. On Android also try a swipe that begins at the edge of the screen, where the system's back gesture waits.

## Tests

Add `react-native-gesture-handler/jestSetup.js` to `setupFiles`. Give the gesture a `testID` and drive it with `fireGestureHandler(getByGestureTestId('swipe'), […])`. From 3.5.0 on, a `GestureDetector` outside a root view throws in tests, so render inside `GestureHandlerRootView`.

For styles use Reanimated's resolver and matcher: `resolver: 'react-native-reanimated/jest/resolver'`, `require('react-native-reanimated').setUpTests()`, fake timers, then `expect(view).toHaveAnimatedStyle({ … })`. A test proves the logic. Whether it feels right, only a phone tells.
