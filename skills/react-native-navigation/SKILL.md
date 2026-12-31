---
name: react-native-navigation
description: Builds and repairs navigation in React Native apps with React Navigation or Expo Router, including tabs, sheets, deep links, Android back and safe areas. Use it when you add a screen or a tab, when a link opens the wrong place, or when back leads somewhere odd.
license: MIT
metadata:
  version: "1.1"
---

# React Native navigation

Most navigation code works when you tap through it once. It fails when a link starts the app, when someone presses back, or after signing out.

1. **Find out which router is used, and its version.** An `app` or `src/app` folder with `_layout` files means Expo Router.
   - React Navigation 7: `navigate` never goes back. Use `popTo('Orders')`. To reach a nested screen, name the parent: `navigate('OrdersTab', { screen: 'Order', params: { id } })`.
   - Expo Router from SDK 56: no imports from `@react-navigation/*`. From SDK 58: always a complete address. Open `references/expo-router.md`.
2. **Draw the tree first:** which screens share tabs, which cover the tabs, which need a session. A detail screen that several tabs open belongs in the stack around the tabs. Otherwise back leads to the first screen of another tab.
3. **Pass ids, not objects.** `{ id: '42' }` works from a link, after a restart and with fresh data. Values from a link are text and can be anything: check them.
4. **Let the session choose the screens.** Show the signed-in or the signed-out group by condition (`if: useIsSignedIn`, or `Stack.Protected`). Do not navigate by hand after sign-in or sign-out: old screens would stay in the history. Hiding a screen protects nothing on the server.
5. **Handle Android back.** Every level goes back one step, an open sheet closes first, the first screen leaves the app. Add an own `BackHandler` only inside `useFocusEffect`, remove the subscription, and return `true` only when you handled it.
6. **Protect unsaved input by saving a draft.** `usePreventRemove` covers back inside the app, not closing the app or changing the tab.
7. **Set the safe area** with `react-native-safe-area-context`: `useSafeAreaInsets` on content that a header or a tab bar does not cover already. The `SafeAreaView` of `react-native` is deprecated and does nothing for Android, where apps now draw behind the system bars.
8. **Connect links** and test them as in `references/deep-links.md`.
9. **Before you add** a form sheet, native tabs or a large title, read `references/native-screens.md`.

Traps:

- Two fast taps on a row open the screen twice when you use `push`.
- Screens below the current one stay mounted. Load on focus what must be fresh, and stop video and timers on blur.
- A component defined inside a navigator's render is new every time and loses its state.

Done when you have tried, on both platforms: every new screen by tap, by link with the app closed, by link with the app open, back until the app closes, and sign-out followed by back.
