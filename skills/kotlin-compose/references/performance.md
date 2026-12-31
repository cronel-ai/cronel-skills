# Recomposition and stability

## First measure

1. Build a release variant with R8. Debug numbers say nothing.
2. Record a system trace with composition tracing, or run a Macrobenchmark for start and scrolling.
3. Use the recomposition counts in the Layout Inspector to find the place. A high count alone is no fault if each one is cheap.

A Baseline Profile often helps start and first scroll more than any change in the code. Check whether the project has one and whether it still covers the main paths.

## What changed with strong skipping

Since Kotlin 2.0.20:

- Composables with unstable parameters can be skipped too. Unstable values are compared as the same instance (`===`), stable ones with `equals`.
- Lambdas are remembered by the compiler. Do not wrap them by hand.

So `List` instead of `ImmutableList` is no longer a fault by itself. The question now is: **does somebody create a new instance each time?**

```kotlin
// New list on each pass: the child runs every time
Orders(items = orders.filter { it.open })

// Same instance until the orders change
val open = remember(orders) { orders.filter { it.open } }
Orders(items = open)
```

Better still, filter in the `ViewModel`.

Marking a model as `@Immutable` makes Compose compare it with `equals`. With a large collection inside, that can cost more than it saves. Mark only small classes that are really never changed. A wrong mark hides updates.

To see what the compiler thinks:

```kotlin
composeCompiler {
  reportsDestination = layout.buildDirectory.dir("compose_compiler")
}
```

Classes from modules without the Compose compiler count as unstable. List them in a stability configuration file instead of wrapping each one.

## Read late

A state that changes with every frame should not be read in composition.

```kotlin
// Composes on every scroll step
Box(Modifier.offset(y = scroll.value.dp))

// Only the layout step runs
Box(Modifier.offset { IntOffset(0, scroll.value) })
```

The same goes for `graphicsLayer { alpha = … }` and `drawBehind { … }`. For a child, pass `() -> Int` instead of `Int`.

## Fast value, slow result

"Show the button when the list is not at the top" depends on a value that changes all the time but gives a new answer rarely:

```kotlin
val showButton by remember { computedStateOf { listState.firstVisibleItemIndex > 0 } }
```

- `computedStateOf` exists from Compose 1.13. It keeps no result, so use it for cheap checks.
- Before 1.13, or when the calculation is expensive and read often, use `derivedStateOf`.
- When the result changes as often as the input, use neither. `val full = "$first $last"` is enough.
- Do not give the value you read inside as a key to `remember`.

## Lazy lists

- The key comes from the data. An index or `hashCode()` moves state to the wrong row after a change.
- Do not nest a list that scrolls in the same direction. Use one list with several `item` and `items` blocks.
- A row that is 0 high until its image has loaded makes the list compose far too many rows. Give it a fixed size.
- To count what people saw, or to start a video, use `Modifier.onVisibilityChanged(minDurationMs = 500, minFractionVisible = 0.5f) { visible -> … }`, placed before `padding`. An effect in the row can also run for rows prepared off screen.
- Rows should read only their own data. Passing the whole screen state into each row updates all of them.
- State inside a row is gone when it leaves the screen, unless it is saved. Keep selection and open rows in the state of the screen.

## Layouts

`ConstraintLayout` for Compose is deprecated since the release of November 2026. Do not start new screens with it. Rows, columns and custom layouts measure their children once, so nesting them is cheap.

## Check

Same phone, same build type, same data. Write down frame times before and after, not only the number of recompositions.
