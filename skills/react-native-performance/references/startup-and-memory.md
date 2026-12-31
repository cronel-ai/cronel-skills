# Start-up, size and memory

## Start-up

Measure a cold start of a release build on Android:

```sh
adb shell am start -S -W com.example.app/.MainActivity
```

`-S` stops the app first. The time it prints ends at the first drawn frame, which may be only the splash screen. Also record the moment when the first screen shows real content: log a line in an effect of that screen, or read the frames of a screen recording.

Then look, in this order:

1. **What does the first screen wait for?** Requests one after another, a session check, fonts, remote settings. Show stored data first and refresh behind it.
2. **What runs when files load?** SDKs that start at the top of a module, large JSON files, a store that reads everything from disk. Start what the first screen does not need after it is visible.
3. **Which screens load too early?** Load rare and heavy screens with `React.lazy`. In a plain React Native app, `require` calls are made lazy for you, but `import` statements are not. With Expo Router, native production builds load all routes at once, so lazy routes do not help there; lazy components do.

In a release build JavaScript is already compiled to bytecode and read from the file when needed. Making the file smaller helps less on a phone than doing less work at launch.

## Size

Find out what is inside before you remove anything.

- Expo: `EXPO_ATLAS=true npx expo export`, then `npx expo-atlas .expo/atlas.jsonl`.
- Plain React Native: build the bundle with a source map and open the map in a viewer. Write both files outside the project:
  `npx react-native bundle --platform android --dev false --entry-file index.js --bundle-output <file.js> --sourcemap-output <file.map>`
- The app itself: Android Studio's APK Analyzer shows native libraries and images. They often weigh more than the JavaScript.

Common finds: an icon package with every icon, a date library with every language, two versions of the same package, images far larger than shown, a development tool that got into production.

On Android, R8 makes the native code smaller. The Expo template turns it on for release builds since SDK 58. The community template still has `enableProguardInReleaseBuilds = false` in 0.89. If you turn it on, test the release build: code found by name at run time may need keep rules, and it fails only there.

What a person downloads is smaller than the file you upload, because the store sends only what one phone needs. Compare the download size shown in the store console.

## Memory

A leak looks like stairs, high use looks like a plateau. Tell them apart:

```sh
adb shell dumpsys meminfo com.example.app
```

1. Open the app, write down the total.
2. Open and close the suspect screen twenty times.
3. Wait a little and read the total again. If it rises with every round, something is kept.

Usual causes:

- An effect that subscribes, sets a timer or adds a listener and returns no clean-up.
- A list or cache in module scope that only grows.
- Native views or modules that keep a reference. See the `react-native-native-modules` skill.
- Screens that stay mounted. In a stack, every screen below the current one is still there, with its images and its video players. Pause them when the screen loses focus.
- Images decoded at full size.

When only one version of React Native shows the growth, look in its issue list before you search your own code.
