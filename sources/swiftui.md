| Claim | Source | Version | Checked |
|---|---|---|---|
| `@State` is a macro: the inline value wins, order in `init`, no second wrapper, no automatic private `init`; `ContentBuilder`, `TupleContent`, ambiguous `overlay` | https://developer.apple.com/documentation/technotes/tn3211-resolving-swiftui-source-incompatibilities-for-state-and-contentbuilder | Xcode 27 | 2026-12-31 |
| With Xcode 26 and older the first value of `@State` is made again with every new view value; an `ObservableObject` in `@State` does not update the view | https://developer.apple.com/documentation/swiftui/state | Xcode 26, 27 | 2026-12-31 |
| `@Observable`: updates only for properties that `body` reads; `@Bindable`, `@Environment` | https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro and https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app | iOS 17 and newer | 2026-12-31 |
| A new `id` resets the state | https://developer.apple.com/documentation/swiftui/view/id(_:) | current | 2026-12-31 |
| `.task`: cancelled when the view goes away or changes identity, runs at once up to the first `await`; `.task(id:)` starts again | https://developer.apple.com/documentation/swiftui/view/task(name:priority:file:line:_:) | iOS 27 SDK | 2026-12-31 |
| Main actor isolation comes from the main declaration of the view, not from an extension | https://developer.apple.com/documentation/swiftui/view | iOS 27 SDK | 2026-12-31 |
| `ForEach`: constant number of views, `-LogForEachSlowPath YES` | https://developer.apple.com/documentation/swiftui/foreach | current | 2026-12-31 |
| Instruments template, update groups, cause-and-effect graph, stored closures, geometry changes | https://developer.apple.com/documentation/xcode/understanding-and-improving-swiftui-performance | Xcode 27 | 2026-12-31 |
| `SWIFT_DEFAULT_ACTOR_ISOLATION`, `SWIFT_APPROACHABLE_CONCURRENCY` | https://developer.apple.com/documentation/xcode/build-settings-reference | Xcode 27 | 2026-12-31 |
| `nonisolated async` functions stay on the caller's actor with the new setting; `@concurrent` | https://github.com/swiftlang/swift-evolution/blob/main/proposals/0461-async-function-isolation.md | Swift 6.2 | 2026-12-31 |
| Default isolation of a module | https://github.com/swiftlang/swift-evolution/blob/main/proposals/0466-control-default-actor-isolation.md | Swift 6.2 | 2026-12-31 |
| UIKit apps need the scene life cycle | https://developer.apple.com/documentation/technotes/tn3187-migrating-to-the-uikit-scene-based-life-cycle | iOS 27 SDK | 2026-12-31 |
| iPhone apps built with the iOS 27 SDK can be resized | https://expo.dev/changelog/sdk-58 | iOS 27 | 2026-12-31 |
| A cancelled load throws `URLError.cancelled` | https://developer.apple.com/documentation/foundation/urlerror/code/cancelled | current | 2026-12-31 |
| iPhone Duo: size classes instead of device or orientation, Xcode 26 builds do not reach under the camera, bars at the side, icon and title, reserved regions, arrangement views | https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo | iOS 27.1 | 2026-12-31 |
| Upright bars need Xcode 27.1; where they appear; text-only and custom items stay horizontal; which items go into the menu first; `axisBehavior` | https://developer.apple.com/documentation/technologyoverviews/adjusting-bar-behavior-on-iphone-duo | iOS 27.1 | 2026-12-31 |
| `ArrangementView`, its styles, and where not to use it | https://developer.apple.com/documentation/swiftui/arrangementview | iOS 27.1 | 2026-12-31 |
| `reservedRegions` and its two kinds | https://developer.apple.com/documentation/swiftui/geometryproxy/reservedregions(kind:options:layoutdirectionbehavior:) | iOS 27.1 | 2026-12-31 |
| `toolbarVerticalEdge`, `toolbarVerticalBehavior` | https://developer.apple.com/documentation/swiftui/environmentvalues/toolbarverticaledge, https://developer.apple.com/documentation/swiftui/view/toolbarverticalbehavior(_:) | iOS 27.1 | 2026-12-31 |
| `topBarPinnedTrailing`, `visibilityPriority`, `ToolbarOverflowMenu` | https://developer.apple.com/documentation/swiftui/toolbaritemplacement/topbarpinnedtrailing, https://developer.apple.com/documentation/swiftui/toolbarcontent/visibilitypriority(_:), https://developer.apple.com/documentation/swiftui/toolbaroverflowmenu | iOS 27 | 2026-12-31 |
| `swipeActionsContainer` for rows outside a `List` | https://developer.apple.com/documentation/swiftui/view/swipeactionscontainer() | iOS 27 | 2026-12-31 |
