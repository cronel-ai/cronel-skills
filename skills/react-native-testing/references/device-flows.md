# Flows on a device

Use the tool the project already has. For a new project, compare:

| | Maestro | Detox |
|---|---|---|
| How it sees the app | From outside, through the accessibility tree | From inside, it knows when the app is idle |
| Needs changes in the build | No | Yes |
| Versions | Any app that can be installed | Its README named React Native 0.77 to 0.84 at the end of 2026. Check it before you choose Detox for a newer one |

## A Maestro flow

```yaml
appId: com.example.app
---
- launchApp:
    clearState: true
- tapOn: "Sign in"
- tapOn:
    id: "email"
- inputText: "test@example.com"
- tapOn: "Continue"
- extendedWaitUntil:
    visible: "Your orders"
    timeout: 15000
- takeScreenshot:
    path: orders
```

What goes wrong most often:

- **Text has to match all of it**, as plain text or as a regular expression. `tapOn: "Total"` does not find "Total (3)"; `.*Total.*` does. Once you use a pattern, escape signs such as `(`, `$` and `.`: `.*Total \(3\).*`.
- **`id` is the `testID`** of React Native.
- **A button inside a pressable card cannot be found on iOS.** The outer element swallows the inner ones. Set `accessible={false}` on the outer and `accessible` on the inner one, then check with a screen reader that both still make sense.
- **Permissions are granted by default** by `launchApp`. Write a second flow with `permissions: { all: deny }`, or nobody ever sees that screen.
- `clearState` does not empty the iOS Keychain. An old session can survive. Add `clearKeychain: true`, but only on a simulator made for tests: it empties the whole Keychain.
- In Expo Go there is no app of your own to launch. Use `openLink` with the development address, or better, install a build.
- The menu of a development build covers the first screen. Test a release build.

Run it and keep the results:

```sh
maestro test --format junit --output build/report.xml ./e2e
```

## Test accounts

Use accounts and a server made for tests. Never run a flow that pays, sends messages or deletes data against production. If the only server is the real one, stop and ask.

## Flows worth having

1. First start: install, onboarding, sign-in, first useful screen.
2. The one action the app exists for.
3. A link from outside, once with the app closed and once with it open.
4. Go offline in the middle of a write, come back, see one result and not two.
5. The Android back button on every level, until the app closes.

## Evidence

A screenshot from the command line, without a flow:

```sh
xcrun simctl io booted screenshot ios.png
adb exec-out screencap -p > android.png
```

Open the file and describe what is on it. Compare it with the design or with the picture from before the change. "The command succeeded" is not evidence: the picture may show an error screen, a loading spinner or a permission dialog.

Check that the build on the device contains your change. Change a visible word if you are not sure.

## When a flow fails only sometimes

Look at the screenshot of the failed step before you raise a time limit. The usual causes: a system dialog, a keyboard over the button, data left over from the last run, an animation that moves the target. The `flaky-tests` skill has the full procedure.
