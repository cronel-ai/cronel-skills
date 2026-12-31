# Expo Modules API

Checked with Expo SDK 58. It also works in a plain React Native project after `expo` has been installed there.

Start a module inside the app:

```sh
npx create-expo-module@latest --local
```

It is linked by itself. Build the app again afterwards; a reload is not enough.

## Which version of the API

| | 1.0 | 2.0 |
|---|---|---|
| Looks like | `Function("name") { … }` in a `definition` | `@ExpoModule` and `@JS` on normal methods |
| State at the end of 2026 | Stable | Public beta, from SDK 59 |

Follow the modules the project already has. Use 1.0 for something that has to ship on SDK 58 or older.

## Threads: the two versions differ

In 1.0, `Function` runs on the JavaScript thread and `AsyncFunction` runs off it:

```swift
AsyncFunction("hashFile") { (path: String) -> String in
  try FileHasher.sha256(path)          // already off the JavaScript thread
}
AsyncFunction("share") { (url: URL) in
  self.presentShareSheet(url)
}.runOnQueue(.main)                    // UI
```

```kotlin
AsyncFunction("hashFile") Coroutine { path: String ->
  withContext(Dispatchers.IO) { FileHasher.sha256(path) }
}
```

In 2.0, `async` and `suspend` functions **start on the JavaScript thread**. The word `async` alone moves nothing:

```swift
@JS(.concurrent)
func hashFile(path: String) async throws -> String { try FileHasher.sha256(path) }
```

```kotlin
@JS
suspend fun hashFile(path: String): String =
  withContext(Dispatchers.IO) { FileHasher.sha256(path) }
```

For UI, use `@MainActor` in Swift and `Dispatchers.Main` in Kotlin. When you move a module from 1.0 to 2.0, check every asynchronous function for this. It compiles, works, and freezes the app only with large files.

## Events

```swift
Events("onLevelChange")
OnStartObserving("onLevelChange") { self.reader.start() }
OnStopObserving("onLevelChange") { self.reader.stop() }
OnDestroy { self.reader.stop() }
```

Start the sensor in `OnStartObserving`, not when the module is created. Then nothing runs while nobody listens. Closures you hand to a system service should hold the module weakly: `[weak self]`.

In JavaScript, `useEvent` from `expo` gives the newest value to a component, and `module.addListener(...)` returns a subscription that you have to remove.

## Errors

Throw a named exception instead of a text. JavaScript then gets a code made from the class name, here `ERR_FILE_MISSING`. Renaming the class changes the code.

```swift
final class FileMissingException: Exception {
  override var reason: String { "The file does not exist" }
}
```

```kotlin
class FileMissingException :
  CodedException("The file does not exist", null)
```

## Views

- `View(MyView.self) { Prop("url") { (view: MyView, url: URL) in … } }`. Functions inside `View` run on the main thread.
- A `Prop` runs whenever its value changes, one prop at a time. When work depends on several props, collect them and do the work once in `OnViewDidUpdateProps`.
- Clean up in `OnViewDestroys` on Android. iOS does not have it: use `deinit` of the view.

## Settings in native projects

If the module needs a permission text, a manifest entry or a capability, write a config plugin. A change made by hand in a generated `ios` or `android` folder is gone after the next `prebuild`.

## Check

- `npx expo-doctor@latest` reports modules in the wrong version.
- Call the slow function while a list scrolls and a JavaScript animation runs. If the animation stops, the work is on the JavaScript thread.
