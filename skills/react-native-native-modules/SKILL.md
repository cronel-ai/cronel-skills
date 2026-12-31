---
name: react-native-native-modules
description: Writes and repairs native modules and native views for React Native in Swift and Kotlin, with the right thread, clean-up and types. Use it when an app needs a platform feature no library covers, or when a module blocks the app, leaks, or is not found.
license: MIT
metadata:
  version: "1.1"
---

# React Native native modules

Most examples on the web show the old bridge (`RCT_EXPORT_METHOD`, `ReactContextBaseJavaModule`, `NativeEventEmitter`). Current modules start from a typed spec or from the Expo Modules API.

1. **Check that you need one.** Look for a maintained library that supports the installed React Native version. Native code has to be repaired at every upgrade.
2. **Choose the kind:**

   | Situation | Use |
   |---|---|
   | The project already has `expo`, or may add it | Expo Modules API: Swift and Kotlin, no Objective-C. `references/expo-modules.md` |
   | No `expo` allowed, or shared C++ code | Turbo Module or Fabric component. `references/turbo-modules.md` |
   | The module exists already | Its own kind. Do not convert it on the way |

3. **Write the JavaScript side first:** names, types, errors, what happens on a platform without the feature. Keep it small. Pass a file path, not the content of the file.
4. **Decide the thread of every function.** This is where most faults come from.
   - A function that returns a value directly runs on the JavaScript thread and stops the app while it works. Use it only for values already in memory.
   - Everything else returns a promise and does its work on a background queue.
   - UI calls go to the main thread.
5. **End every promise exactly once,** on every path: cancel, denied permission, app sent to the background, screen closed. Reject with a stable code that JavaScript can check.
6. **Clean up.** Whatever you start (observer, sensor, timer, player), stop it when the last listener leaves and when the module is destroyed. A reload in development destroys modules too, so a leak shows up after a few reloads.
7. **Test both platforms in a release build.** On Android, R8 can remove classes that are found only by name.

Traps:

- "Module not found" right after you wrote it: the app was not built again. Native code does not arrive with a JavaScript reload, and Expo Go never contains it.
- An event sent before JavaScript has loaded the module is lost. Offer a function that returns the current state as well.
- Keep no `Activity` in a field. Ask for the current one when you need it, and handle `null`.
- React Native may leave out views that only lay out their children, so a native parent gets other children than you wrote. Set `collapsable={false}` on each child, or `collapsableChildren={false}` on the parent.
- Without its permission text in `Info.plist`, the call to a protected iOS resource fails and can crash the app.

Done when the function works on both platforms in a release build, was called once with the permission denied, and twenty reloads or screen changes leave no second listener behind.
