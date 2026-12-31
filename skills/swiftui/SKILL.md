---
name: swiftui
description: Writes and repairs SwiftUI views with one clear owner for each state, stable identity, work that is cancelled in time, and few updates. Use it when a view shows old data, loses its state, reloads too often, scrolls badly, stops compiling with a newer Xcode, or has to fit the folding iPhone Duo.
license: MIT
metadata:
  version: "1.1"
---

# SwiftUI

A view is a short-lived description. SwiftUI keeps the state, and finds it again through the identity of the view. Most faults are a wrong owner or a changed identity.

1. **Read the settings of the project:** Xcode version, minimum iOS, Swift language mode, `SWIFT_DEFAULT_ACTOR_ISOLATION`, `SWIFT_APPROACHABLE_CONCURRENCY`. They decide which code is right. With Xcode 27, read `references/xcode-27.md` first: `@State` is a macro now, and some older code fails or changes its result.
2. **Give each value one owner:**

   | The view… | Use |
   |---|---|
   | creates it and keeps it | `@State private var` (values and `@Observable` objects) |
   | reads what the parent has | `let` |
   | changes what the parent has | `@Binding`, or `@Bindable` for an `@Observable` object |
   | gets it from far above | `@Environment(Model.self)` |

   Follow the project when it uses `ObservableObject`. Then the owner is `@StateObject`; an `ObservableObject` in `@State` does not update the view.
3. **Do not copy a parameter into state.** The copy is made once and does not follow the parent. Pass the value, or give the view a new `.id(item.id)` if editing should start again.
4. **Keep identity stable.** `ForEach` needs an id from the data, not the index and not `UUID()` made in `body`. Two branches of an `if` are two views, and switching drops the state. Prefer `.opacity(isOn ? 1 : 0.5)` to an `if` with two copies.
5. **Load in `.task(id:)`.** It starts again when the id changes and is cancelled when the view goes away. `onAppear { Task { … } }` is not cancelled.
   ```swift
   .task(id: userID) {
     do { user = try await api.user(userID) }
     catch is CancellationError { }
     catch { if !Task.isCancelled { self.error = error } }
   }
   ```
   A cancelled `URLSession` request throws `URLError.cancelled`, which is why the last line asks.
6. **Move heavy work off the main actor** on purpose. `async` alone does not do it; `references/performance.md` shows what does.
7. **Let the size decide the layout,** not the device model. For iPhone Duo read `references/iphone-duo.md` first.
8. **Check all states** in previews or on the simulator: empty, loading, error, long text, largest text size, dark mode, right to left.

Traps:

- `.task` runs again when someone comes back. Do not reload what is still fresh.
- `AnyView` and `.id(UUID())` "fix" an update fault by throwing the view away each time.
- Sheets: use `sheet(item:)`, not a flag plus a separate value. The two can disagree.
- `swipeActions` in a `ScrollView` instead of a `List` need `.swipeActionsContainer()` on the scroll view (iOS 27).

Done when the fault no longer appears after going away and back, turning the phone, and changing the data while the view is open.
