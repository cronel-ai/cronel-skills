# System bars, camera cutout and keyboard

From `targetSdk` 36 an app always draws behind the system bars, on Android 16 and newer. The way to opt out ended with that version. So every screen has to say who keeps its content clear of the bars.

The rule: **each edge is handled once, by one owner.** Text under the status bar means nobody did it. A gap twice as high as it should be means two did.

## Set up once

```kotlin
override fun onCreate(savedInstanceState: Bundle?) {
  super.onCreate(savedInstanceState)
  enableEdgeToEdge()          // the same look on older Android versions
  setContent { App() }
}
```

In the manifest, each activity with a text field needs `android:windowSoftInputMode="adjustResize"`. That is how the app gets to know the height of the keyboard.

## With a Scaffold

`Scaffold` works out the space and hands it to you. It does not apply it.

```kotlin
// Wrong: the padding is ignored, the first row lies under the top bar
Scaffold(topBar = { OrdersBar() }) { _ -> LazyColumn { … } }

// Wrong: rows are cut off at the edge instead of passing behind the bar
Scaffold(topBar = { OrdersBar() }) { inner ->
  LazyColumn(Modifier.padding(inner)) { … }
}

// Right
Scaffold(topBar = { OrdersBar() }) { inner ->
  LazyColumn(
    modifier = Modifier.consumeWindowInsets(inner),
    contentPadding = inner,
  ) { … }
}
```

`consumeWindowInsets` tells everything inside that this space is taken care of. Leave it out, and an `imePadding()` or a second `Scaffold` further in adds the same space again.

## Who does what

| Part | Insets |
|---|---|
| Bars of Material 3 (`TopAppBar`, `NavigationBar`, `NavigationRail`) | Handle their own. Add no `statusBarsPadding()` around them |
| Bars of Material 2 | Do nothing. Pass `windowInsets` (from 1.6.0) |
| `NavigationSuiteScaffold` | Its own bar only. The content gets no padding, so each screen inside needs a `Scaffold` or its own insets |
| A screen without a `Scaffold` | `Modifier.safeDrawingPadding()` for text and buttons. Pictures and backgrounds may go to the edge |

Modifiers such as `systemBarsPadding()` inform only what is nested inside them. A neighbor in the same `Column` does not know about it and adds its own space.

## Keyboard

```kotlin
Column(
  Modifier
    .padding(inner)
    .consumeWindowInsets(inner)
    .imePadding()
    .verticalScroll(rememberScrollState())
) { … }
```

- `imePadding()` stands before `verticalScroll()`. Then the visible area gets smaller. The other way round, only the content gets longer.
- `WindowInsets.safeDrawing` contains the keyboard already. With `contentWindowInsets = WindowInsets.safeDrawing` on the `Scaffold`, leave `imePadding()` out.
- A button that should stay above the keyboard belongs outside the scrolling part, inside the part with `imePadding()`.

## Check

Look at each screen with gesture navigation and with three buttons, held sideways with a camera cutout, with the keyboard open on the last field, and with a list scrolled to its end. The last row has to come clear of the bar, and no gap may be doubled.
