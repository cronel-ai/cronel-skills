# Moving to `material_ui` and `cupertino_ui`

Checked with Flutter 3.50. The packages reached 1.0 together with Flutter 3.47. The libraries inside the SDK get no new work since 3.44 and are deprecated since 3.50.

## What goes wrong

`Material` from `package:flutter/material.dart` and `Material` from `package:material_ui/material_ui.dart` are two classes. A widget from one side does not find the `Theme`, `Material`, `Scaffold` or `ScaffoldMessenger` of the other side.

In a debug build you see "No Material widget found". A release build skips that check and fails only when somebody taps, with "Null check operator used on a null value". So try migrated screens in debug and tap everything.

## Migrate the whole app in one change

1. Commit first. List the dependencies that build widgets, and look in their changelogs for the version that moved to `material_ui`.
2. Run the fix, then add what it left out:
   ```sh
   dart fix --apply --code=migrate_design_widgets
   flutter pub add material_ui      # only if it is missing in pubspec.yaml
   dart fix --apply                 # once more, for the rest
   ```
   Read the diff: the second `dart fix` also applies fixes that have nothing to do with this.
3. Put the translations right. The delegates for Material and Cupertino now come from the package:
   ```dart
   MaterialApp(
     localizationsDelegates: GlobalMaterialLocalizations.delegates, // includes Cupertino and Widgets
   )
   ```
   If `flutter_localizations` is still imported, the names clash (`ambiguous_import`). Remove the import, or keep only `show GlobalWidgetsLocalizations`.
4. With `flutter gen-l10n`, be on 3.50.2 or newer and generate again. In 3.50.0 and 3.50.1 the generated list still points to the old delegates, and languages other than English fail at run time.
5. Search for old imports that are left. Aim for none in `lib/`.

## A dependency has not moved yet

`MaterialUiCompatibilityBridge` in `MaterialApp.builder` hands theme and translations down to old widgets:

```dart
builder: (context, child) {
  // ignore: deprecated_member_use
  return MaterialUiCompatibilityBridge(child: child!);
},
```

It works only in an app that has moved. It does not help when:

- the old widget looks for a `Material` above it (`InkWell`, `ListTile`, `TextField`). Wrap that one widget, not the app:
  ```dart
  import 'package:flutter/material.dart' as legacy;

  legacy.Material(
    type: legacy.MaterialType.transparency,
    child: OldWidget(),
  )
  ```
- it calls `Scaffold.of` or `ScaffoldMessenger.of`. There is no way around that: take a newer version of the dependency.
- its functions take or return Material types such as `ColorScheme`. The compiler refuses them.

Remove the bridge when the last dependency has moved.

## A dependency has moved, the app has not

The bridge does not work in this direction. The dependency's widgets show the default light theme without any message, and dialogs fail for lack of translations. Stay on the dependency's previous major version until the app moves.

## You publish a package

Moving is a breaking change for its users. Raise the major version and say so in the changelog.
