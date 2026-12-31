---
name: kotlin-compose
description: Writes and repairs Jetpack Compose screens with state in the right place, effects that end, and little recomposition. Use it when a screen loses its input after rotation, runs an effect twice or never, scrolls badly, recomposes all the time, or lies under the system bars or the keyboard.
license: MIT
metadata:
  version: "1.1"
---

# Jetpack Compose

A composable can run at any time, many times, or be dropped halfway. Code is right when that makes no difference.

1. **Read the versions first:** the Compose BOM, the Kotlin version, `compileSdk`. Advice about stability from before Kotlin 2.0.20 is mostly out of date, because strong skipping has been the default since then.
2. **Choose by how long the value has to live:**

   | It has to survive | Use |
   |---|---|
   | Recomposition | `remember` |
   | Rotation, not the end of the process (player, bitmap) | `retain` (Compose 1.10 and newer) or a `ViewModel` |
   | The end of the process (input, tab, filter) | `rememberSaveable`, or `SavedStateHandle` in the `ViewModel` |
   | Everything | Database |

   Save ids and short texts, not lists of objects. The space for saved state is small, and too much of it crashes the app.
3. **State goes down, events go up.** The screen composable takes a state object and callbacks. Only one thin wrapper knows the `ViewModel`. Then previews and tests need no app.
4. **Collect with `collectAsStateWithLifecycle()`.** `collectAsState()` goes on while the app is in the background.
5. **Do nothing but describe in the body.** No request, no log event, no writing to state that the same body has read before. That last one never stops recomposing.
6. **Pick the effect by its trigger.** See `references/effects.md`.

   | Trigger | Use |
   |---|---|
   | A click | The callback itself, with `rememberCoroutineScope()` or the `ViewModel` |
   | A value changes | `LaunchedEffect(value)` |
   | Something has to be ended as well | `DisposableEffect(key)` |
   | Screen visible or in front | `LifecycleStartEffect`, `LifecycleResumeEffect` |

7. **Give rows a key** from the data, unique and of a type that fits into a `Bundle`, and a `contentType` when the rows differ.
8. **Handle each screen edge once.** The padding a `Scaffold` hands you is not applied for you. Before you touch system bars or the keyboard, read `references/insets.md`.
9. **Measure before you tune,** in a release build with R8. Debug builds are far slower. See `references/performance.md`.

Traps:

- `remember { mutableStateOf(user.name) }` keeps the first name for good. Use `remember(user.id) { … }`.
- `LaunchedEffect(Unit)` with a callback inside uses the first callback. Wrap it with `rememberUpdatedState`.
- A `LaunchedEffect` in a row does not mean the row was seen: lists compose rows ahead. Use `Modifier.onVisibilityChanged` (Compose 1.9).
- A one-time message in a `StateFlow` appears again after rotation. Remove it from the state once it was shown.

Done when the screen keeps its input after rotation and after `adb shell am kill com.example.app` in the background, and every effect you wrote ends when you leave.
