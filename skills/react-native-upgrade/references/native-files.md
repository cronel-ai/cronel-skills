# Native files

For projects that keep `ios/` and `android/` in git. The Upgrade Helper of the React Native community shows the difference between two templates on a web page. The same as plain text, with your two versions:

```sh
curl -fsSL https://raw.githubusercontent.com/react-native-community/rn-diff-purge/diffs/diffs/0.88.0..0.89.1.diff
```

Expo projects use Expo's native upgrade page instead. Paths begin with `RnDiffApp/`; read your app's name there, and in a monorepo the folder of the app. Do not run it through `git apply`: your project has its own changes on top, so take it over by hand. A `GIT binary patch` block is a file you cannot copy from text. For `gradle-wrapper.jar`, let Gradle write it, with `./gradlew wrapper --gradle-version <version>` in `android/`. Run it twice; only the second run renews the jar.

For every file in the diff decide: take it, already there, or not for us. Write down the third kind with the reason.

## iOS

**Scenes.** An app built with Xcode 27 does not start when it lacks the scene life cycle. It compiles without an error, so only launching it shows the problem. Needed from React Native 0.88:

1. a `SceneDelegate.swift` that starts React Native;
2. `UIApplicationSceneManifest` in `Info.plist`, with `UIApplicationSupportsMultipleScenes` set to `false`;
3. links passed on from the scene, both when the app is open and when the link starts it.

SDKs that ask you to add lines to `AppDelegate` (sign-in, push, attribution) may stop receiving events. Test each of them: open a link while the app is closed, and while it is open. Windows can also change size now, so stop reading the screen size once at start.

**CocoaPods or Swift packages.** Since 0.89 new projects use Swift Package Manager. Existing ones stay on CocoaPods until you switch. Do not switch in the same step as the upgrade.

- On CocoaPods: `bundle exec pod install` after changing packages. If versions conflict, run `pod update <name>` for that pod, not for all.
- Already on Swift packages: `npx react-native spm update`, then clean the build folder once.

**Swift modules on 0.89.** `constantsToExport` has to return a non-optional value:

```swift
// no longer compiles
override func constantsToExport() -> [AnyHashable: Any]! { [:] }
// compiles
override func constantsToExport() -> [AnyHashable: Any] { [:] }
```

## Android

Compare these with the template of the target version: the Gradle wrapper version, `android/build.gradle` (SDK levels, NDK, Kotlin), `gradle.properties`, `MainApplication`, `MainActivity`, the manifest.

**Gradle plugin 9 (0.87).** The template keeps the older behavior with two lines. Without them, libraries that are not ready for it fail to build:

```properties
android.builtInKotlin=false
android.newDsl=false
```

**A higher `targetSdkVersion` changes how the app behaves**, not only how it is built. The template of 0.89 uses 37. Expo SDK 58 uses 36. Decide this on purpose and test:

| Target | What changes |
|---|---|
| 36 | No way to opt out of drawing behind the system bars. The predictive back gesture is on; native `onBackPressed` is not called. On large screens, fixed orientation and size limits are ignored |
| 37 | Access to devices on the local network needs a permission. Changing `static final` fields by reflection fails, which breaks some old libraries |

Google Play asks for 36 since 31 August 2026, so 36 is enough if 37 causes trouble.

**Libraries on 0.89.** One that ships generated JNI code fails to build until its author generates it again. The error appears in the C++ step and looks like your fault. Look for a newer release of that library first.

## When the build fails

1. Read the first error, not the last one.
2. Is it in your code, in a library or in the tools? The path in the message tells you.
3. For a library: installed version, newest version, its issue list with the React Native version as the search word.
4. Clean the output of that platform only, and build again. Before you delete a folder, look at what is in it.
5. Create an empty project with the target version. If the library fails there too, it is not your project.
