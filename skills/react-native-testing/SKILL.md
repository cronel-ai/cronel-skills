---
name: react-native-testing
description: Tests React Native and Expo apps with component tests, short flows on a simulator or device, and a look at the real screen. Use it when a mobile screen needs tests, when tests broke after a library upgrade, or before you say that a change in the app works.
license: MIT
metadata:
  version: "1.0"
---

# React Native testing

Component tests run in Node. They see no layout, no keyboard, no native code and no Android back button. A green run there does not show that the screen works.

1. **Choose the level by what can break.**

   | Risk | Test |
   |---|---|
   | Calculation, reducer, date or price format | Plain unit test |
   | What a screen shows for loading, empty, error, full | Component test |
   | Navigation, keyboard, permission, link, native library | Flow on a simulator or device |
   | Look, overlap, cut-off text | Screenshot that you open and look at |

2. **Look at the installed versions** of `@testing-library/react-native`, `react-native` and `expo` before you write a line. Version 14 made `render`, `renderHook`, `rerender`, `unmount`, `fireEvent` and `act` asynchronous. A missing `await` gives errors that point elsewhere. See `references/component-tests.md`.
3. **Write component tests from the outside.** Find things by role, label or text, press them, and check what the person would read. Replace the network and native modules, not your own components and hooks.
4. **Write few flows:** the three to five paths that would hurt most if they failed. Start each one from a known state. See `references/device-flows.md`.
5. **Run flows on a release build** before a release. Shrinking, missing keep rules and start-up without the development server show up only there.
6. **Look at the screen yourself.** Take a screenshot after the last step and open it. Check at least: small phone, large text, dark mode, keyboard open, Android and iOS.
7. **See the test fail once.** Break the behavior on purpose, run, then repair it.

Traps:

- A mock for a native module that always succeeds hides denied permissions and missing hardware. Add those cases.
- Large snapshots of a screen get updated without reading. Check single values instead.
- `testID` everywhere hides that a button has no name for a screen reader. Use role and label first.
- A fixed `sleep` in a flow is slow and still fails now and then. Wait for something on the screen.
- If no simulator is available, say that the flow was not run. Do not report it as passed.

Done when the new test failed without the change and passes with it, and you can show a screenshot of the changed screen from each platform you claim.
