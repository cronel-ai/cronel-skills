---
name: over-the-air-updates
description: Sends JavaScript changes of an Expo or React Native app to installed apps without a store release, and takes a bad one back, with EAS Update. Use it when you publish an update over the air, widen or end a rollout, roll back, choose a runtime version, or find that an update does not arrive on the phone.
license: MIT
metadata:
  version: "1.0"
---

# Updates over the air

An update reaches real users without a review. It may only change JavaScript and assets, and it must fit the native code of the build it lands on.

1. **Publish nothing before the person has said yes to this update.** The same goes for every command that changes what users get: `eas update`, `update:edit`, `update:republish`, `update:rollback`, `update:roll-back-to-embedded`, `update:revert-update-rollout`, `channel:edit`, `channel:rollout`, `channel:pause`, anything with `--force-end-active-rollout`, and a push that starts a workflow which publishes.
2. **Collect what would go out.** These commands only read:
   ```sh
   git status --short                      # what is not committed is bundled too
   eas channel:view production             # the branch behind the channel
   eas update:list --branch production     # last updates, rollouts in progress
   npx expo-updates runtimeversion:resolve --platform ios
   eas build:list --channel production --status finished
   ```
3. **Check that installed builds can run it.** Ask of every change since that build: new package with native code, config plugin, SDK version, `ios/`, `android/`? Compare with `eas fingerprint:compare --build-id <id> --environment production`. If native code changed, stop: this needs a new build with a new runtime version. The same runtime version sends the update to builds that lack the code, and they crash.
4. **Try it first** in a release build with the same runtime version on another channel. By default the first cold start downloads the update and the next one runs it, so start twice.
5. **Show this and ask:**

   | | |
   |---|---|
   | Changes since the last update | commits, plus anything uncommitted |
   | Channel → branch | production → production |
   | Platforms, runtime version | iOS and Android, 2.4.0 |
   | Environment | production |
   | Share of users | 10 % |
   | Way back | the update before this one |

6. **Publish exactly that:**
   ```sh
   eas update --channel production --environment production --platform all \
     --rollout-percentage 10 --message "Fix empty cart after login"
   ```
   Without `--rollout-percentage` everybody gets it. SDK 55 and newer require `--environment`, and local `.env` files are then ignored.
7. **Watch, then ask again before you widen it.** `eas update:view <group> --insights` shows launches and crash rate; `eas update:edit <group> --rollout-percentage 50` widens it.

If it goes wrong, or you must publish while a rollout is running, read `references/way-back.md` first. To choose a runtime version policy, or when an update does not arrive, read `references/setup-and-misses.md`.

Bug fixes suit this way. Apple's rule 2.5.2 forbids downloaded code that adds or changes features; that goes through the store (`store-release` skill).

Done when the update runs on a device on that channel, the numbers were looked at, and the person knows the share reached and the way back.
