# The `android` and `ios` folders

Versions checked with Flutter 3.50.4. For another release, look at Flutter's list of breaking changes between the old and the new version.

## Raise Flutter

1. Write down the old version, and make sure the working tree is clean.
2. Read the breaking changes of every release in between, not only the last one.
3. Raise it the way the project pins it, in CI too. A CI on the old version hides the problem or creates a new one.
4. `flutter pub outdated`, `dart fix --dry-run`, `flutter analyze`.
5. Build both platforms in release mode. A debug build on one of them proves little.

## Android

Flutter 3.50 refuses to build below these versions:

| Tool | At least | Where |
|---|---|---|
| Android Gradle plugin | 9.1.1, and below 10 | `android/settings.gradle(.kts)` |
| Gradle | 9.3.1 (9.5.0 for plugin 9.3.1) | `android/gradle/wrapper/gradle-wrapper.properties` |
| Kotlin Gradle plugin, if applied | 2.4.10 | `android/settings.gradle(.kts)` |
| JDK | 17 | `flutter doctor -v` |

An app created with 3.44 or 3.47 is below that until somebody edits the files. Raise the plugin and Gradle together. Coming from plugin 8, read Flutter's page about built-in Kotlin first: version 9 brings Kotlin itself.

`--android-skip-build-dependency-validation` only silences the check. Do not leave it in a script.

## iOS

**Start-up crash with Xcode 27.** Apps built with it must use the scene life cycle. From Flutter 3.41 on, `flutter run` or `flutter build ios` converts the project if `AppDelegate` was never changed. If it was, the tool prints a warning and you do it by hand. Plugin registration and your own method channels move out of `didFinishLaunchingWithOptions`:

```swift
@main
@objc class AppDelegate: FlutterAppDelegate, FlutterImplicitEngineDelegate {
  func didInitializeImplicitFlutterEngine(_ engineBridge: FlutterImplicitEngineBridge) {
    GeneratedPluginRegistrant.register(with: engineBridge.pluginRegistry)
    let channel = FlutterMethodChannel(
      name: "app/battery",
      binaryMessenger: engineBridge.applicationRegistrar.messenger())
    // channel.setMethodCallHandler { … }
  }
}
```

Code that reads `window?.rootViewController` during launch may crash now; move it to the same method. `Info.plist` needs the scene entries as well; Flutter's page on UIScene has them.

**Swift packages.** Since 3.44 Flutter fetches native dependencies with Swift Package Manager and uses CocoaPods only for plugins that lack support. So both can be in one project, and that is fine. Remove the `Podfile` only when every plugin supports Swift packages and nobody added own pods to it. The central CocoaPods registry takes no new versions since 2 December 2026: a plugin that comes only from there gets no more fixes that way.

## Deep links with a plugin

Since 3.27 Flutter handles deep links itself. If a plugin such as `app_links` does it, switch Flutter's own handling off, or both compete for the link:

- `Info.plist`: `FlutterDeepLinkingEnabled` = `false`
- `AndroidManifest.xml`, inside the `activity`: `<meta-data android:name="flutter_deeplinking_enabled" android:value="false" />`

## Flavors

If the project has flavors, build and test the one that ships: `flutter build appbundle --flavor <name> -t lib/<entry>.dart`. Scripts, CI and the shared schemes in Xcode show which names exist.
