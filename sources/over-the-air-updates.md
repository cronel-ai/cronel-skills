Current on 2026-12-31: Expo SDK 58 (`expo-updates` 58.0.25), eas-cli 28.5.0. That every changing command needs a yes, the table to show before publishing, the 10 % in the example, and the order in which to look for a missing update are our judgement. Expo's pages disagree about the `fingerprint` policy: the page on runtime versions offers it, the page on deploying calls it experimental.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Channel, branch, platform and runtime version decide which build gets an update | https://docs.expo.dev/eas-update/how-it-works/ | SDK 58 | 2026-12-31 |
| Commands and their options | https://github.com/expo/eas-cli/blob/v28.5.0/packages/eas-cli/README.md | 28.5.0 | 2026-12-31 |
| Uncommitted changes are bundled; the group only notes that the folder was not clean | https://github.com/expo/eas-cli/blob/v28.5.0/packages/eas-cli/src/commands/update/index.ts | 28.5.0 | 2026-12-31 |
| `runtimeversion:resolve` | https://github.com/expo/expo/blob/sdk-58/packages/expo-updates/cli/src/cli.ts | SDK 58 | 2026-12-31 |
| The same runtime version with new native code gives an incompatible update; setting a policy per platform | https://docs.expo.dev/eas-update/runtime-versions/ | SDK 58 | 2026-12-31 |
| What each policy does | https://docs.expo.dev/versions/v58.0.0/sdk/updates/ | SDK 58 | 2026-12-31 |
| `appVersion` is the default; `fingerprint` not yet widely recommended; channel fixed in the build, changeable at run time since SDK 54 | https://docs.expo.dev/eas-update/deployment/, https://docs.expo.dev/eas-update/channel-surfing/ | SDK 58 | 2026-12-31 |
| `--environment` required since SDK 55, `.env` files not used with it, secret values not available | https://docs.expo.dev/eas/environment-variables/usage/ | SDK 55 and newer | 2026-12-31 |
| Download at a cold start, use at the next; `checkForUpdateAsync`, `fetchUpdateAsync`, `reloadAsync` | https://docs.expo.dev/eas-update/download-updates/ | SDK 58 | 2026-12-31 |
| One rollout per branch, platform and runtime version; publishing stops during a rollout; the flag that ends it goes to all users; branch-based rollouts | https://docs.expo.dev/eas-update/rollouts/ | eas-cli 24.9.0 and newer | 2026-12-31 |
| Two kinds of rollback | https://docs.expo.dev/eas-update/rollbacks/ | SDK 58 | 2026-12-31 |
| Going back can be unsafe after stored data changed; the 10 seconds; when the app goes back by itself | https://docs.expo.dev/eas-update/error-recovery/ | SDK 58 | 2026-12-31 |
| Reasons why an update does not show | https://docs.expo.dev/eas-update/debug/ | SDK 58 | 2026-12-31 |
| Downloaded code may not add or change features | https://developer.apple.com/app-store/review/guidelines/#2.5.2 | guidelines of 16 October 2026 | 2026-12-31 |
