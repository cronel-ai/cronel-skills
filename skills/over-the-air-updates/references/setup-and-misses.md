# Setting up, and updates that do not arrive

Checked with Expo SDK 58.

## How an update finds a build

Three things have to match exactly:

| | Set where |
|---|---|
| Platform | the build |
| Runtime version | app config, fixed at build time |
| Channel | `eas.json` build profile, fixed at build time; the channel points to a branch, and that can be changed later |

Since SDK 54 an installed release build can also be told at run time to use another channel. Look for `setUpdateRequestHeadersOverride` or similar in the code if a build behaves differently from its profile.

## Runtime version policy

Keep the policy the project has. Changing it cuts installed builds off from later updates until people install a new one, so it belongs in a store release of its own, after a question.

| Policy | Strength | Weakness |
|---|---|---|
| `appVersion` | easy to read; what the tool sets by default | nobody notices when native code changed but `version` did not |
| `nativeVersion` | a new value for every build number | iOS and Android drift apart; every build is cut off from the last |
| `fingerprint` | changes by itself when native code changes | needs builds more often; Expo's pages disagree on whether to recommend it yet |
| a fixed text | full control | somebody has to remember |

With `appVersion` or a fixed text, make this the rule in the project: whoever adds a native package or a config plugin raises the version in the same change. The `ios` or `android` part of the config wins over the general one, so look there too.

## The update does not arrive

Work through it in this order. The first mismatch is usually the answer.

1. **Kind of build.** Updates work in release builds. In development with the local server they are off.
2. **Started twice?** By default the app downloads on a cold start and shows it on the next. Putting it in the background is not a cold start.
3. **Channel of the build**: `eas build:view <id>`. A build without a channel gets nothing. Repair the profile and build again.
4. **Branch behind the channel**: `eas channel:view <channel>`. An update on another branch does not count.
5. **Runtime version**: compare the build with the update in `eas update:list --branch <branch>`. `1.4.0` and `1.4` are different.
6. **Platform**: was it published with `--platform ios` only?
7. **Share**: during a rollout this phone may be among those who do not get it.
8. **Paused channel**: `eas channel:view <channel>` shows its status.
9. **It arrived and crashed.** The app went back by itself, and you see the old one. A missing `EXPO_PUBLIC_` value is a frequent reason: with `--environment` only the values stored at Expo for that environment count, and secret ones are not available. Compare with `eas env:list --environment production`; read names only and do not print values.

In the app, log `Updates.channel`, `Updates.runtimeVersion`, `Updates.updateId` and `Updates.isEmbeddedLaunch` in a hidden screen. That settles most of these questions without guessing.

## Faster than two starts

`Updates.checkForUpdateAsync()`, `fetchUpdateAsync()` and `reloadAsync()` let the app fetch and apply it while it is open. Call `reloadAsync()` only at a moment when nothing can be lost, for example after the user has tapped "Restart". Do not block every start until an update has loaded: on a slow network people sit in front of the splash screen.
