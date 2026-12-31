# Google Play

Checked on 31 December 2026. The Play Console shows the dates that count for this app.

## Dates

| From | What |
|---|---|
| 31 August 2026 | New apps and updates target API 36. Apps below 35 are no longer offered to new people on newer phones |
| 30 September 2026 | Android checks in the first countries that apps come from a verified developer. More countries follow in 2027 |
| 1 February 2027 | Updates of apps that target Android 15 or higher need support for memory pages of 16 KB |

Check the page size in an APK you installed for testing:

```sh
zipalign -v -c -P 16 4 app.apk
```

A failure names the library. Usually a newer release of it solves the problem. Build your own C or C++ code with NDK r28 or newer, which does it by default.

## Numbers and keys

- `versionCode` has to be higher than every one before, in all tracks, and can never be used again. The largest possible value is 2100000000, so a date with hours and minutes in it does not fit.
- **There are two keys.** You sign the upload with the upload key. Google signs what people install with the app signing key. If the upload key is lost, the account owner can ask for a new one. An app signing key you kept yourself cannot be replaced by Google when it is lost.
- Sign-in, maps and links check the fingerprint of the app signing key. If they work in your build and fail from the store, add Google's fingerprint from the Play Console to that service.
- Never put a keystore or its password into the repository. See the `secrets-hygiene` skill.

## Before the first release

- A personal account made after 13 November 2023 needs a closed test first: at least 12 people, opted in for 14 days in a row. Plan for it early.
- The first production release goes to everybody. There is no percentage for it. Use the closed or open test to start small.

## Forms

In "App content": privacy policy, ads, access for reviewers, target age, content rating, data safety. Fill in the access for reviewers when any part needs an account. If people can create an account, the app needs a way to delete it, and there has to be a web link that does the same.

The data safety form also covers what SDKs collect. Take the list of SDKs from the build, not from memory.

## Texts

App name 30 characters, short description 80, full description 4,000. Two to eight phone screenshots.

In name and icon: no emoji, no words in capitals unless the brand is written so. Nowhere on the page: rankings ("#1"), prices and discounts, praise without a name, lists of keywords.

## Release

1. **Know what the button does.** Once a change is approved, it goes live by itself unless managed publishing is on. For a release at a chosen time, turn that on first.
2. Internal test, then closed test, then production with a small percentage.
3. The percentage does not rise by itself. Someone has to raise it, so agree on dates.
4. To stop: halt the roll-out. Nobody else gets it, but those who have it keep it. There is no way back to an older `versionCode`. The fix is a higher number with the old or repaired code.
5. After a halt, resuming reaches the same people again.
6. Change texts and pictures about new features when the roll-out reaches everybody. Until then most people read about something they do not have.

Review can take seven days or longer for some accounts. Do not promise a day.

## After release

Look at the crashes and "not responding" rate of the new version alone, not at the average of all versions. Compare it with the old version at the same age. Check devices with little memory and the oldest Android version you support.

R8 shortens names in release builds. Without the `mapping.txt` of exactly this build, the crash reports cannot be read. App bundles usually carry it; check one report to be sure.
