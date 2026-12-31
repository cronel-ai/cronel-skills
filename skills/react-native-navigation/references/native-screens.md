# Form sheets, native tabs and large titles

Checked with React Navigation 7, Expo SDK 58 and `react-native-screens` 4.30. Here the system draws, so the two platforms differ. Look at both.

## Sheet from the bottom

```tsx
<Stack.Screen
  name="filter"
  options={{
    presentation: 'formSheet',
    sheetAllowedDetents: [0.4, 1],   // or 'fitToContents'
    sheetInitialDetentIndex: 0,
    sheetGrabberVisible: true,       // iOS only
  }}
/>
```

- Without `sheetAllowedDetents` the sheet has full height.
- Write the heights in ascending order. A wrong order or an index that does not exist is reported only in development. In production a wrong index silently becomes the default.
- Android takes at most three heights and ignores the rest.
- With `'fitToContents'` the content needs a height of its own. `flex: 1` gives none:

```tsx
// Wrong with 'fitToContents'
<View style={{ flex: 1 }}><FilterForm /></View>
// Right
<View style={{ padding: 24 }}><FilterForm /></View>
```

- If the area below short content looks see-through, set `contentStyle: { backgroundColor }`.
- A sheet is a route: it has an address, and a link can open it. In Expo Router the layout then needs an anchor, or there is no screen behind the sheet. See `references/expo-router.md`.

## Native tabs

| | Import |
|---|---|
| Expo Router, SDK 58 | `expo-router/native-tabs` |
| Expo Router, SDK 54 to 57 | `expo-router/unstable-native-tabs` |
| React Navigation 7 | `@react-navigation/bottom-tabs/unstable` |

They are no drop-in replacement for the JavaScript tabs. Before you switch an app over, check:

- **At most five tabs on Android.**
- **No header.** In Expo Router, put a `Stack` inside each tab.
- **The height of the bar cannot be measured** in Expo Router, and on an iPad the bar can sit at the top. Take out code that adds a fixed number at the bottom.
- **Safe area** (Expo Router from SDK 55): Android adds the bottom inset for you, the other sides are yours. iOS adjusts only the first `ScrollView` of a screen. If you add the bottom inset as well, there is a gap.
- **Scrolling to the top and a bar that turns transparent** depend on finding that scroll view. Make it the first child of the screen, or give the wrapper `collapsable={false}`:

```tsx
<View collapsable={false} style={{ flex: 1 }}>
  <ScrollView>…</ScrollView>
</View>
```

- **`FlatList`** has no scroll to top and no shrinking bar here. If the bar is see-through over the list, set `disableTransparentOnScrollEdge`.
- **Icons in React Navigation:** iOS does not scale image files. Supply `icon.png`, `icon@2x.png` and `icon@3x.png`, or use an SF Symbol.
- **Web:** the native tabs of React Navigation do not run there.

The React Navigation version may change in a minor release. Pin it and read its notes before an update.

## Large title and search field on iOS

The title shrinks only when a scroll view fills the screen and the system may move its content:

```tsx
<ScrollView contentInsetAdjustmentBehavior="automatic">…</ScrollView>
```

The same goes for `headerSearchBarOptions`. On a screen without a scroll view, set `headerTransparent: false` yourself.

With `headerTransparent: true` the content always starts at the top edge. Add the height from `useHeaderHeight()`.

Done when you have opened the sheet at each height with the keyboard up, switched tabs with a long list scrolled down, and looked at both platforms in light and dark.
