---
name: react-native-upgrade
description: Upgrades a React Native or Expo project one version at a time, with the native iOS and Android files, the libraries and a test on both platforms. Use it when a project has to move to a newer React Native or Expo SDK, or when a build broke after such an upgrade.
license: MIT
metadata:
  version: "1.1"
---

# React Native upgrade

The version number in `package.json` is the small part. Most failures come from native files that were not updated and from libraries that do not support the new version yet.

1. **Decide who chooses the version.** With `expo` in `package.json`, the SDK does. Never raise `react-native` alone. Look up the pair in Expo's version table (SDK 58 has 0.88, SDK 57 has 0.86).
2. **Make a clean start.** Everything committed, own branch, a release build of the old version running on both platforms. Write down what was already broken and take screenshots of the main screens.
3. **Plan the steps.** One Expo SDK at a time. From 0.81 or older, stop at 0.81 (SDK 54), turn on the New Architecture there and test. Since 0.82 it cannot be turned off, so later you could not tell the two causes apart.
4. **Read what changed** in every version on the way, not only the last: `references/version-notes.md` and the release posts. Search the project for each removed name.
5. **Check libraries before you install.** For each one with native code:
   ```sh
   npm view react-native-reanimated peerDependencies
   ```
   Version 4.9 accepts only React Native 0.87 to 0.89 and one Worklets version. If a library has no release for the target, stop and ask: wait, replace it or patch it.
6. **Change the packages, then the native side.**
   - Expo without its own native folders: `npx expo install expo@^58.0.0 --fix`, then `npx expo-doctor@latest`. Generate `ios` and `android` again. Delete them only if git ignores them; if they are committed, someone may have edited them.
   - Native folders in git: fetch the difference between the two templates as text and go through every file, not just the ones you know. The address and the details are in `references/native-files.md`.
7. **Build clean** on both platforms, debug and release. Old build output hides errors.
8. **Test on both:** cold start, sign-in, a link from outside, push, keyboard, Android back, rotation, one screen per native library, and the update path: install the old store version, then the new one over it. People have data.

Traps:

- `patch-package` patches belong to one version. Check whether each is still needed.
- After an upgrade the old development build no longer fits. Make a new one.
- Do not send the new JavaScript over the air to old installs. Raise the runtime version; see the `over-the-air-updates` skill.
- Do not mix in refactoring. It hides which change broke what.

Done when both release builds pass the list above and you can name every line of the template diff you left out, with the reason.
