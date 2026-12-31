# iPhone Duo, the phone that folds

Checked with the iOS 27.1 and 27.2 SDK. The app runs on a small outer screen and a large inner one, moves between them while it is open, and can be half folded. An app that already resizes well on iPad needs little.

## First: does it use the whole screen?

An app built with Xcode 26 or older does not reach under the status bar and the camera. Upright bars (below) appear only in apps built with Xcode 27.1 or newer. Build with the current Xcode, then look at every screen closed, open, half folded, and turned in each of them. Sheets and popovers too.

## Layout

- Decide by size class and by the space the view gets. Not by device model, not by orientation, not by `UIScreen.main.bounds`.
- Keep state above the place where the layout switches. If closing the phone swaps one branch of an `if` for another, what somebody typed is gone.
- Standard containers (`NavigationSplitView`, `TabView`, sheets) avoid the fold and the camera by themselves. Only a view that places its content itself has to ask:

```swift
if #available(iOS 27.1, *) {
  GeometryReader { proxy in
    let folds = proxy.reservedRegions(kind: .division)     // the fold, while half folded
    let covers = proxy.reservedRegions(kind: .occlusion)   // camera, Dynamic Island
    // place buttons and text outside these frames
  }
}
```

## Bars can stand upright

On the outer screen, and on the inner one held sideways, the system puts navigation bar, toolbar and tab bar together at the side.

| Your item | What happens there |
|---|---|
| has an icon and a title | shown as an icon, with its title in the overflow menu |
| has only a title | stays behind in a horizontal bar |
| is a custom view | stays behind in a horizontal bar |

```swift
// Wrong: cannot go into the upright bar
ToolbarItem { Button("Share") { share() } }

// Right
ToolbarItem { Button("Share", systemImage: "square.and.arrow.up") { share() } }
```

- Put items into the bar of a `NavigationStack` or `NavigationSplitView` with `.toolbar`. A bar you drew yourself does not turn.
- Use placements that say what an item is for: `.cancellationAction` for close, `.topBarPinnedTrailing` (iOS 27) for the one main action.
- When space runs out, `.visibilityPriority(.high)` keeps an item, and `ToolbarOverflowMenu` holds what may always sit in the menu (both iOS 27).
- A button that changes between text and icon, such as Select and its checkmark, jumps from one bar to the other. Give both states an icon, or keep the item in place with `.axisBehavior(.horizontalOnly)` (iOS 27.1).
- A floating control of your own can follow the bar with `@Environment(\.toolbarVerticalEdge)` (iOS 27.1). It is `nil` where there is no such bar.
- `.toolbarVerticalBehavior(.disabled)` (iOS 27.1) switches the upright bar off. Keep it for full-screen video and the like, not as a cure for a missing icon.

## Two views that belong together

`ArrangementView` (iOS 27.1) lays out a main and a second view next to each other, or on top of each other and apart when the phone is half folded:

```swift
ArrangementView { PlayerControls() } secondary: { VideoPlayerView() }
  .arrangementViewStyle(.overlay)      // or .split
```

Do not put it into a list, a scroll view or a split view, and do not put a split view or tab view into it: parts can become unreachable. With `.split`, a closed phone held sideways shows only the main view, so nothing important may live in the second one alone.

## Older systems

Everything marked iOS 27.1 needs `#available`, and the other branch has to be a complete screen, not an empty one. Set this once near the top, so that the same person never switches between the branches.

Done when no text is cut off, no button lies in the fold, every action can be reached closed and open, and the content of a half-filled form survives folding.
