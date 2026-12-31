# Speed and concurrency

## Measure

Profile a release build on a real device: Product, Profile, then the SwiftUI template in Instruments. Two different faults look the same to the eye:

- **One body is slow.** Look at the long updates.
- **Many bodies are quick, but run far too often.** Look at the update groups, open the cause-and-effect graph and follow it back to what started them.

## Fewer updates

- With `@Observable`, a view depends only on the properties its `body` reads. So read late: pass the object down and read `item.title` in the small view that shows it, not in the parent.
- With `ObservableObject`, every published change updates every view that observes the object. That is the main reason to move, one model at a time.
- Do not put a value that changes many times per second (scroll offset, timer, drag) into the environment or into a large model.
- In `onGeometryChange`, round the value or compare it with a limit before you store it.
- A content closure stored in a view makes it update more often. Store the built content instead:

```swift
struct Card<Content: View>: View {
  let content: Content
  init(@ViewBuilder content: () -> Content) { self.content = content() }
  var body: some View { content.padding() }
}
```

## Lists

- Each element of `ForEach` should give the same number of views. An `if` without `else` directly inside gives one or none, and the list then has to look at all rows. Wrap it in a stack, or filter the data before. The launch argument `-LogForEachSlowPath YES` prints these cases.
- Sort and filter in the model when the data changes, not in `body`.
- Create formatters once. Load images in the size they are shown.

## Where does the code run

`body` and the other members of a view run on the main actor when the type declares `View` in its main declaration. If the conformance is written in an extension, the rest of the type is not isolated by it.

For a plain `async` function in another type, it depends on the settings:

| Setting | A `nonisolated async` function runs |
|---|---|
| `NonisolatedNonsendingByDefault` off | Away from the caller's actor |
| On (part of approachable concurrency) | On the caller's actor. Called from a view, that is the main actor |

With `SWIFT_DEFAULT_ACTOR_ISOLATION = MainActor`, everything without another mark is on the main actor as well. So the same line can freeze one app and not the other. State it in the code (Swift 6.2 and newer; `@concurrent` already means `nonisolated`):

```swift
@concurrent
func decode(_ data: Data) async throws -> [Item] {
  try JSONDecoder().decode([Item].self, from: data)
}
```

What crosses the border has to be `Sendable`. A struct of values is. If the compiler complains about a class, pass a copy of the values instead of silencing it with `@unchecked Sendable`.

## `.task`

- It runs without a pause up to the first `await`. Heavy work before that point blocks the first frame.
- Cancelling is a request. Loops have to ask: `try Task.checkCancellation()`.
- After an `await` the world may have changed. Before you store a result, check that it still belongs to what is on the screen. With `.task(id:)` and a check for cancelling, that is covered.
- For work that must finish although the person leaves (saving, uploading), do not use `.task`. Let the model own that task.

## Check

Record the same action before and after. Compare the number of body updates and the longest one, not the feeling.
