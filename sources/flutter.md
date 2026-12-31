Current on 2026-12-31: Flutter 3.50.4 with Dart 3.14.4. The order of the steps, what counts as a reason to stop, the advice to migrate in one change, and what a widget test should look for are our judgement. The numbers about tests were read in the source of `flutter_test` at tag 3.50.4.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Material and Cupertino as packages since 3.47, frozen in the SDK since 3.44, deprecated in 3.50; `migrate_design_widgets`; bridge and its limits; debug and release behaviour; `gen-l10n` right from 3.50.2 | https://docs.flutter.dev/release/breaking-changes/material-ui-and-cupertino-ui | 3.50 | 2026-12-31 |
| The lower bound of the SDK constraint sets the language version | https://dart.dev/resources/language/evolution#language-versioning | Dart 3.14 | 2026-12-31 |
| `onReorderItem` replaces `onReorder` | https://docs.flutter.dev/release/breaking-changes/deprecate-onreorder-callback | 3.44 | 2026-12-31 |
| `RadioGroup` | https://docs.flutter.dev/release/breaking-changes/radio-api-redesign | 3.35 | 2026-12-31 |
| `DropdownButtonFormField.initialValue` | https://docs.flutter.dev/release/breaking-changes/deprecate-dropdownbuttonformfield-value | 3.35 | 2026-12-31 |
| A `SnackBar` with an action stays until closed | https://docs.flutter.dev/release/breaking-changes/snackbar-with-action-behavior-update | 3.38 | 2026-12-31 |
| `ListTile` inside a coloured widget is reported | https://docs.flutter.dev/release/breaking-changes/list-tile-color-warning | 3.44 | 2026-12-31 |
| Check `mounted` after an asynchronous gap | https://dart.dev/tools/linter-rules/use_build_context_synchronously | Dart 3.14 | 2026-12-31 |
| A future made in `build` starts again on each rebuild | https://api.flutter.dev/flutter/widgets/FutureBuilder-class.html | 3.50 | 2026-12-31 |
| What hot reload leaves out | https://docs.flutter.dev/tools/hot-reload | 3.50 | 2026-12-31 |
| Least versions of the Android tools; `android/` is not changed by an upgrade; plugin 10 refused | https://docs.flutter.dev/release/breaking-changes/android-build-tool-minimum-versions | 3.50 | 2026-12-31 |
| UIScene with Xcode 27, automatic conversion, `didInitializeImplicitFlutterEngine` | https://docs.flutter.dev/release/breaking-changes/uiscenedelegate | 3.41 and newer | 2026-12-31 |
| Swift Package Manager by default since 3.44, CocoaPods as the way out, registry read-only | https://docs.flutter.dev/packages-and-plugins/swift-package-manager/for-app-developers | 3.44 and newer | 2026-12-31 |
| Deep link flag with third-party plugins | https://docs.flutter.dev/release/breaking-changes/deep-links-flag-change | 3.27 and newer | 2026-12-31 |
| Flavors | https://docs.flutter.dev/deployment/flavors | 3.50 | 2026-12-31 |
| Test surface 800 × 600, answer 400, `pumpAndSettle` until no frame is scheduled, pending timer message, warning on a missed tap | https://github.com/flutter/flutter/tree/3.50.4/packages/flutter_test/lib/src | 3.50.4 | 2026-12-31 |
| Golden files differ between systems | https://api.flutter.dev/flutter/flutter_test/matchesGoldenFile.html | 3.50 | 2026-12-31 |
| Plugins in widget tests | https://docs.flutter.dev/testing/plugins-in-tests | 3.50 | 2026-12-31 |
