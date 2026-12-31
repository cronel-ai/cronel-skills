---
name: flutter
description: Builds, changes and tests Flutter apps in Dart, and moves them to a newer Flutter release without half-migrated widgets. Use it when you write or fix widgets, state or navigation in a Flutter project, raise the Flutter or Dart version, look into a build that broke after that, or write widget tests.
license: MIT
metadata:
  version: "1.0"
---

# Flutter

Flutter changed a lot between 3.35 and 3.50, so what you remember may be the old way. The installed version and the project's own code decide.

1. **Look at the version first.** If the project pins one (a `.fvmrc`, for example), use that, not the one on the machine.
   ```sh
   flutter --version
   grep -A3 'environment:' pubspec.yaml
   grep -rhoE "package:(flutter/(material|cupertino)|material_ui|cupertino_ui)" lib | sort | uniq -c
   ```
   The lower bound under `sdk:` decides which Dart syntax you may write.
2. **Stay with the widget library the project imports.** Since 3.47 Material and Cupertino also exist as the packages `material_ui` and `cupertino_ui`; 3.50 deprecates the old imports, which still work. The classes have the same names but are different types, so mixing them breaks at run time. Before you migrate, or if you see "No Material widget found", read `references/material-packages.md`.
3. **Write what the installed version expects:**

   | Old | Since | Now |
   |---|---|---|
   | `onReorder` with `newIndex -= 1` | 3.44 | `onReorderItem`, without the correction |
   | `Radio(groupValue:, onChanged:)` | 3.35 | a `RadioGroup` around the radios |
   | `DropdownButtonFormField(value:)` | 3.35 | `initialValue:` |
   | `SnackBar` with an action closes by itself | 3.38 | only with `persist: false` |
   | `ListTile` in a coloured `Container` | 3.44 | give the colour to a `Material` |

4. **Keep the project's own way** for state, routing and folders. Whatever it uses:
   - after an `await`, check `if (!context.mounted) return;` before you use `context`;
   - create a `Future` in `initState`, not inside `build`, or `FutureBuilder` starts it again on every rebuild;
   - dispose controllers, focus nodes and subscriptions.
5. **See the change run.** Hot reload does not run `main()` or `initState()` again. After a change in Kotlin or Swift code, stop the app and start it anew.
6. **Before you raise Flutter or touch `android/` or `ios/`**, read `references/native-projects.md`. `flutter upgrade` leaves the build tool versions in `android/` as they are.
7. **Test:** `flutter analyze`, then `flutter test`. If a widget test hangs, misses a tap or gets a 400 answer, read `references/widget-tests.md`.

**Stop and ask** before you raise Flutter, move to `material_ui`, or drop an Android or iOS version, if that was not the task.

Done when the analyzer shows nothing new, the tests pass, and you have used the changed screen on a device or simulator.
