# What Xcode 27 changed

Checked with Xcode 27 (Swift 6.4, iOS 27 SDK). Run `xcodebuild -version` first. A team or a build server may still use Xcode 26, where the older rules count, so write code that is right in both.

## `@State` is a macro

**The value given in the declaration wins.** This compiles and shows 0:

```swift
struct Counter: View {
  @State private var count = 0
  init(start: Int) { count = start }        // thrown away
}
```

Leave out the first value when `init` sets it. Set all other properties before it:

```swift
struct Counter: View {
  let title: String
  @State private var count: Int

  init(title: String, start: Int) {
    self.title = title                      // first
    self.count = start                      // then the state
  }
}
```

The value from `init` counts only the first time this view appears. Later changes of `start` do nothing. See step 3 of the skill.

**An object in `@State` is created once.** With Xcode 26 and older, `@State private var model = Model()` ran `Model()` each time the parent was drawn, and threw the extra ones away. If `Model.init` opens a file, starts a timer or registers an observer, that is a real fault there. Keep `init` empty of side effects and start the work in `.task`. That is right in both versions.

**Errors you may see**

| Message or sign | Reason | Repair |
|---|---|---|
| "variable used before being initialized" in `init` | State set before other properties | Remove the value from the declaration if there is one, then set the other properties first and the state last. Changing only the order leaves a value that is thrown away |
| An `init` in an extension of the view cannot call `self.init(…)` any more | With private `@State`, the struct no longer gets its automatic private `init` | Write that `init` yourself |
| Another property wrapper on an `@State` property fails | Both create the same hidden storage | Remove the other one |

## One builder for all content

`@ViewBuilder` is now part of a common `ContentBuilder`. Normal views need no change. Look here when something fails:

- Code that names `TupleView` in a type: the type is now `TupleContent`. Better: return `some View`.
- "Ambiguous use of 'opacity'", for example in `.overlay(Color.black.opacity(0.2).blendMode(.multiply))`. Use the form with a closure: `.overlay { … }`. The same goes for `.background`.

## Scenes

A UIKit app without the scene life cycle does not start when it is built with the iOS 27 SDK. Apps with a SwiftUI `App` already have it. Mixed apps have to check: is there an `AppDelegate` that creates a window itself?

## iPhone with changing sizes

iPhone apps can change their size while they run, most of all on the folding iPhone Duo (see `iphone-duo.md`). Do not read `UIScreen.main.bounds` and do not decide by device model. Use the size class, `containerRelativeFrame`, `ViewThatFits`, or a layout that adapts.

## New functions

Before you use something new, look up the version it needs and compare it with the minimum iOS of the project. If it is newer, wrap it:

```swift
if #available(iOS 27, *) { … } else { … }
```

The two branches are two identities. Do not switch between them at run time.
