# Effects and state

Checked with Compose 1.13 (BOM 2026.11.01), which needs Kotlin 2.2 and `compileSdk` 37.1.

## Keys

An effect starts again when a key changes. So ask for each value used inside: should a change restart the work?

- Yes: make it a key.
- No, but the newest value should count: `rememberUpdatedState`.

```kotlin
@Composable
fun AutoLogout(sessionId: String, timeout: Duration, onTimeout: () -> Unit) {
  val currentOnTimeout by rememberUpdatedState(onTimeout)
  LaunchedEffect(sessionId, timeout) {   // a new session starts the clock again
    delay(timeout)
    currentOnTimeout()                   // the newest callback
  }
}
```

`LaunchedEffect(Unit)` and `LaunchedEffect(true)` are right only when the work belongs to the whole life of this spot on the screen. For "load the data once", the `ViewModel` is the better place: the effect runs again after each rotation and each return to the screen.

## Ending things

`DisposableEffect` must end with `onDispose`. If you have nothing to end, it is the wrong effect.

```kotlin
DisposableEffect(player) {
  val listener = PlayerListener()
  player.addListener(listener)
  onDispose { player.removeListener(listener) }
}
```

For work tied to the visible screen (camera, location, playing), a composable that stays in the tree is not told when the app goes to the background. Use the lifecycle version:

```kotlin
LifecycleStartEffect(tracker) {
  tracker.start()
  onStopOrDispose { tracker.stop() }
}
```

## Reading state as a flow

To react to a fast value without recomposing for each change:

```kotlin
LaunchedEffect(listState) {
  snapshotFlow { listState.firstVisibleItemIndex }
    .distinctUntilChanged()
    .collect { index -> onVisibleItem(index) }
}
```

## Scopes

`rememberCoroutineScope()` ends when the composable leaves. A save that is started there is cancelled when the person goes back quickly. Start saving in the `ViewModel` scope, or in a scope of the app when it has to finish in any case.

Do not catch `CancellationException` together with everything else. If you catch `Exception` around a suspending call, throw that one again.

## `retain`

It keeps an object over rotation without a `ViewModel`. It does not survive the end of the process. Never keep something in it that belongs to the `Activity`, such as a view or an activity context: that is a leak. For such classes there is the `@DoNotRetain` mark.

## Text fields

The `BasicTextField` with `value` and `onValueChange` and the text fields of Material 2 are deprecated since 1.13. In Material 3 1.5 the old form still works. For new code, use the state form. It avoids the jumping text that appears when the value takes a detour through a slow flow:

```kotlin
val name = rememberTextFieldState(initialText = profile.name)
OutlinedTextField(
  state = name,
  lineLimits = TextFieldLineLimits.SingleLine,
  inputTransformation = InputTransformation.maxLengthTrim(40),
)
```

`maxLengthTrim` cuts what is too long, `maxLengthReject` refuses the whole change. They replace `maxLength`, which is deprecated; older versions have only that one.

Do not mix both forms in one form. To react to typing, collect `snapshotFlow { name.text }` in a `LaunchedEffect`, with a pause before a search.

## Test

- Rotate with text in every field and an open dialog.
- Put the app in the background, run `adb shell am kill com.example.app`, and open it from the list of recent apps. Swiping it away is a different case: the saved state is deleted then.
- In a test, `StateRestorationTester` does the same without a device.
