# What breaks, version by version

Checked at the end of 2026. For newer versions read the release post. Search the project for the names in the second column.

| React Native | Look for | What to do |
|---|---|---|
| 0.81 | `SafeAreaView` from `react-native`; own `onBackPressed()` in native code; JavaScriptCore | Use `react-native-safe-area-context`. The back gesture of Android 16 is on by default. JavaScriptCore moved to a community package |
| 0.82 | `newArchEnabled=false`, `RCT_NEW_ARCH_ENABLED=0` | Ignored from here on. Move to the New Architecture on 0.81 first |
| 0.84 | A setting that chooses the old Hermes | Hermes V1 is the default engine. iOS uses precompiled binaries by default |
| 0.85 | `preset: 'react-native'` in the Jest config; `StyleSheet.absoluteFillObject` | Install `@react-native/jest-preset` and use it as the preset. Use `StyleSheet.absoluteFill` |
| 0.87 | `react-native/Libraries/`, `InteractionManager`, `StatusBar` `backgroundColor` and `translucent`, `ViewProperties`-style types | See "Types" below. Use `requestIdleCallback`; draw behind the status bar yourself; use the `*Props` types |
| 0.87 | Toolchain | Node 22.13, Android Gradle Plugin 9, Kotlin 2.0 or newer |
| 0.88 | Code that reaches into React Native's event internals | Events use a new path. Public event props stay the same |
| 0.89 | `blurOnSubmit`, `@react-native/assets-registry`, `RCTNativeAnimatedModule`, `DefaultNewArchitectureEntryPoint` flags | Use `submitBehavior`; `AssetRegistry` from `react-native`; delete the flags |
| 0.89 | `@react-native/community-cli-plugin` | Has to be in `devDependencies` of a project without Expo |
| 0.89 | `scrollToLocation` with an offset you added for headers | It now counts section and sticky headers. Remove the offset |

Versions 0.83, 0.86 and 0.88 were announced without breaking changes for apps. Native libraries can still break in them.

## Types (0.87)

Imports from inside the package are now type errors, and refs have their own types (`ViewInstance`, `TextInputInstance`).

```ts
// before
import codegenNativeComponent from 'react-native/Libraries/Utilities/codegenNativeComponent';
// after
import { codegenNativeComponent } from 'react-native';
```

If errors come from a library, update that library first. To postpone the work, add this to `compilerOptions` in `tsconfig.json`. It was promised only up to 0.88:

```json
"customConditions": ["react-native", "react-native-legacy-deep-imports"]
```

## Expo SDK

| SDK | React Native | Watch for |
|---|---|---|
| 54 | 0.81 | The last one that can run the old architecture |
| 56 | 0.85 | Expo Router no longer accepts imports from `@react-navigation/*` in app code. `fetch` is now Expo's own. iOS 16.4 is the minimum, Xcode 26.4 to build |
| 57 | 0.86 | Small step. Take at least 57.0.9; earlier ones have a serious memory fault with Reanimated |
| 58 | 0.88 | Router state rebuilt: see the `react-native-navigation` skill. `File.write()` returns a promise. R8 is on in Android release builds. Router tests are asynchronous |
| 59 | 0.89 | In beta at the end of 2026. `expo-file-system/legacy` is deprecated. `expo-app-metrics` moved into `expo-observe`, the thumbnails into `expo-video` |

After SDK 58, test an Android release build with every native feature: code that R8 removes is missed only there. Then add a keep rule for it, or set `android.enableMinifyInReleaseBuilds` to `false` until you know which one.

## When Metro finds a different file

Metro 0.88 (React Native 0.89) resolves `exports` as Node does. If an import of a sub-path fails or behaves differently after the upgrade, look at the `exports` field in the root `package.json` of that library before you change your code.
