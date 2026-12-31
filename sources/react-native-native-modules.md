| Claim | Source | Version | Checked |
|---|---|---|---|
| When to choose Expo Modules and when Turbo Modules | https://docs.expo.dev/modules/overview/ | SDK 58 | 2026-12-31 |
| Spec names (`Native…`), `codegenConfig`, `getEnforcing`, the Gradle task and `pod install` | https://reactnative.dev/docs/turbo-native-modules-introduction | 0.89 | 2026-12-31 |
| `modulesProvider`; no `RCT_EXPORT_MODULE` needed | https://reactnative.dev/docs/the-new-architecture/turbo-modules-with-swift | 0.89 | 2026-12-31 |
| A Turbo Module in Swift needs an Objective-C++ adapter | https://reactnative.dev/docs/the-new-architecture/turbo-modules-with-swift | 0.89 | 2026-12-31 |
| Specs of views end with `NativeComponent`; `componentProvider`; `updateProps:oldProps:` | https://reactnative.dev/docs/fabric-native-components-introduction | 0.89 | 2026-12-31 |
| `codegenNativeComponent` is imported from `react-native` | https://reactnative.dev/docs/strict-typescript-api | 0.89 | 2026-12-31 |
| Events: `CodegenTypes.EventEmitter`, `…SpecBase`, `emitOn…`, `remove()` | https://reactnative.dev/docs/the-new-architecture/native-modules-custom-events | 0.89 | 2026-12-31 |
| Events sent before JavaScript looks the module up are dropped | https://github.com/react/react-native/tree/v0.89.1/packages/react-native-codegen/src/generators/modules | 0.89.1 | 2026-12-31 |
| Clean-up: `invalidate()` on Android, `RCTInvalidating` on iOS | https://reactnative.dev/docs/the-new-architecture/native-modules-lifecycle | 0.89 | 2026-12-31 |
| iOS: modules without an own queue share one serial queue | https://github.com/react/react-native/blob/v0.89.1/packages/react-native/ReactCommon/react/nativemodule/core/platform/ios/ReactCommon/RCTTurboModuleManager.mm | 0.89.1 | 2026-12-31 |
| `methodQueue` is deprecated | https://github.com/react/react-native/blob/v0.89.1/packages/react-native/React/Base/RCTBridgeModule.h | 0.89.1 | 2026-12-31 |
| Android: one shared background thread for modules | https://github.com/react/react-native/blob/v0.89.1/packages/react-native/ReactAndroid/src/main/java/com/facebook/react/runtime/ReactInstance.kt | 0.89.1 | 2026-12-31 |
| iOS views are recycled unless `shouldBeRecycled` returns `NO` | https://github.com/react/react-native/blob/v0.89.1/packages/react-native/React/Fabric/Mounting/RCTComponentViewFactory.mm | 0.89.1 | 2026-12-31 |
| `constantsToExport` returns a non-optional value | https://reactnative.dev/blog/2026/12/09/react-native-0.89 | 0.89 | 2026-12-31 |
| R8 is on in release builds of the Expo template | https://expo.dev/changelog/sdk-58 | SDK 58 | 2026-12-31 |
| A missing purpose string makes the access fail and can crash the app | https://developer.apple.com/documentation/uikit/requesting-access-to-protected-resources | current | 2026-12-31 |
| Modules API 1.0: threads of `Function` and `AsyncFunction`, `runOnQueue`, `Coroutine`, observing, views, `OnViewDestroys` only on Android | https://docs.expo.dev/modules/module-api/ | SDK 58 | 2026-12-31 |
| `create-expo-module --local` | https://docs.expo.dev/modules/get-started/ | SDK 58 | 2026-12-31 |
| Modules API 2.0: public beta from SDK 59 | https://expo.dev/changelog/sdk-59-beta and https://docs.expo.dev/modules/v2/overview/ | SDK 59 beta | 2026-12-31 |
| 2.0: asynchronous functions start on the JavaScript thread, `@JS(.concurrent)`, `withContext` | https://docs.expo.dev/modules/v2/reference/concurrency/ | SDK 59 beta | 2026-12-31 |
| Exceptions: the code is made from the class name | https://docs.expo.dev/modules/v2/reference/errors/ and https://github.com/expo/expo/tree/sdk-58/packages/expo-modules-core | SDK 58, 59 beta | 2026-12-31 |
| Views that only lay out are taken out of the native tree; `collapsable`, `collapsableChildren` | https://reactnative.dev/docs/view#collapsable and https://reactnative.dev/architecture/view-flattening | 0.89 | 2026-12-31 |
