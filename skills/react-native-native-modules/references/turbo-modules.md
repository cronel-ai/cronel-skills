# Turbo Modules and Fabric components

Checked with React Native 0.89. Read the version in the project first.

## Spec

The file name has to begin with `Native`. For a view it has to end with `NativeComponent`. Otherwise the generator skips it without an error.

```ts
// specs/NativeBattery.ts
import { TurboModuleRegistry } from 'react-native';
import type { CodegenTypes, TurboModule } from 'react-native';

export interface Spec extends TurboModule {
  getLevel(): Promise<number>;
  readonly onLevelChange: CodegenTypes.EventEmitter<number>;
}
export default TurboModuleRegistry.getEnforcing<Spec>('Battery');
```

```json
"codegenConfig": {
  "name": "BatterySpec",
  "type": "modules",
  "jsSrcsDir": "specs",
  "android": { "javaPackageName": "com.example.battery" },
  "ios": { "modulesProvider": { "Battery": "RCTBattery" } }
}
```

Use `"type": "all"` when there are modules and views. After every change of the spec, generate again: `./gradlew generateCodegenArtifactsFromSchema` in `android`, `bundle exec pod install` in `ios` for a CocoaPods project. The compiler then names what no longer fits. Do not edit generated files.

`getEnforcing` throws when the module is missing. If one platform does not have it, use `get` and handle `null`.

## iOS

A Turbo Module cannot be written in Swift alone. Keep a thin Objective-C++ file that passes the calls on, and write the logic in Swift.

```objc
// RCTBattery.mm
#import "RCTBattery.h"
#import "ExampleApp-Swift.h"

@implementation RCTBattery { BatteryReader *_reader; }

+ (NSString *)moduleName { return @"Battery"; }

- (instancetype)init {
  if (self = [super init]) { _reader = [BatteryReader new]; }
  return self;
}

- (void)getLevel:(RCTPromiseResolveBlock)resolve reject:(RCTPromiseRejectBlock)reject {
  [_reader readWithCompletion:^(double level) { resolve(@(level)); }];
}

- (std::shared_ptr<facebook::react::TurboModule>)getTurboModule:
    (const facebook::react::ObjCTurboModule::InitParams &)params {
  return std::make_shared<facebook::react::NativeBatterySpecJSI>(params);
}
@end
```

- The header inherits from the generated `NativeBatterySpecBase`. That class contains `emitOnLevelChange:`.
- The Swift class is `@objcMembers public class BatteryReader: NSObject`.
- **Threads:** modules without their own queue share one serial queue. One slow method holds up the others. Start your own `DispatchQueue` for long work. The `methodQueue` property is deprecated.
- **Clean-up:** adopt `RCTInvalidating` and stop everything in `invalidate`.
- From 0.89, `constantsToExport` in Swift returns `[AnyHashable: Any]`, not an optional.

## Android

```kotlin
class BatteryModule(context: ReactApplicationContext) : NativeBatterySpec(context) {
  private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)

  override fun getName() = "Battery"

  override fun getLevel(promise: Promise) {
    scope.launch {
      try {
        promise.resolve(readLevel())
      } catch (e: IOException) {
        promise.reject("E_BATTERY_READ", e)
      }
    }
  }

  override fun invalidate() {
    scope.cancel()
    super.invalidate()
  }
}
```

- Register it in a `BaseReactPackage` with a `ReactModuleInfo` that has `isTurboModule = true`.
- All modules share one background thread, so the same rule applies: long work goes elsewhere.
- Cancelling the scope leaves open promises without an answer. If JavaScript can still be waiting, reject them first.

## Views

- Import `codegenNativeComponent` from `react-native`. On iOS, name the class under `ios.componentProvider`.
- **iOS uses views again.** A view that left the screen comes back with other props. Put every property back in `prepareForRecycle`, or opt out with `+ (BOOL)shouldBeRecycled { return NO; }`. Without it, a list shows the picture or video of another row.
- In `updateProps:oldProps:` compare old and new values, do the expensive part only for a real change, and call `super` last.
- On Android, release players, listeners and bitmaps in `onDropViewInstance`.

## Events in JavaScript

```ts
useEffect(() => {
  const subscription = Battery.onLevelChange(setLevel);
  return () => subscription.remove();
}, []);
```
