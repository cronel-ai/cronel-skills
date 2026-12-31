# Godot versions

Checked on 2026-12-31. Compare with `godot --version`, and with the release policy page in the Godot docs for the state of today.

| Version | State |
|---|---|
| 4.8, 4.7 | Fixes for bugs and security |
| 4.6 | Security and platform fixes only |
| 4.5 and older 4.x | No longer supported |
| 3.6 | Still maintained, but with an older GDScript and other names. Do not move a Godot 3 project to 4 as part of another task. |

## Godot 3 code that no longer works in 4

| Godot 3 | Godot 4 |
|---|---|
| `export var speed = 5` | `@export var speed := 5` |
| `onready var label = $Label` | `@onready var label := $Label` |
| `yield(timer, "timeout")` | `await timer.timeout` |
| `connect("pressed", self, "_on_pressed")` | `pressed.connect(_on_pressed)` |
| `velocity = move_and_slide(velocity)` | set `velocity`, then `move_and_slide()` |
| `KinematicBody2D`, `KinematicBody` | `CharacterBody2D`, `CharacterBody3D` |
| `scene.instance()` | `scene.instantiate()` |
| `get_tree().change_scene(path)` | `get_tree().change_scene_to_file(path)` |
| `File`, `Directory` | `FileAccess`, `DirAccess` |
| `array.empty()`, `array.remove(i)` | `array.is_empty()`, `array.remove_at(i)` |
| `update()` on a canvas item | `queue_redraw()` |
| The `Tween` node | `create_tween()` |

`move_and_slide()` uses the physics step by itself. Do not multiply `velocity` by `delta` for it, and call it from `_physics_process`.

## Changes inside Godot 4

**4.5**
- `resource.duplicate(true)` copies only resources stored inside the same file. For the old result use `duplicate_deep(Resource.DEEP_DUPLICATE_ALL)`.

**4.6**
- New projects use Jolt for 3D physics. An older project keeps what `physics/3d/physics_engine` says, so read it before you tune physics values.
- Scene files get node ids. The first save of an old scene makes a large diff; commit that apart from your change.
- The glow defaults changed, so a scene that uses glow looks different. A person has to compare it.

**4.7**
- A method that overrides one with a typed return takes over that type. If it has no `return`, it no longer compiles.
- Writing one element of a packed array no longer calls the setter of the property. Assign the whole array, or call your update yourself.
- Mouse and keyboard events no longer have device id 0. Check the type of the event, not `event.device == 0`.
- With Jolt, the distance of a `WorldBoundaryShape3D` plane has the other sign.
- New projects stretch the window with `canvas_items` and `expand`.

**4.8**
- C# projects need .NET 10 or later.
- The engine has its own shortcut for full screen, Alt+Enter. If the game has one too, take one of them out.
- A script can no longer inherit from its own inner class.

## Upgrading

Take one minor version at a time, on a branch, with the page "Upgrading to Godot 4.x" of the docs open. Open the project once so that everything is imported again, run it, and commit the changed files before you go on. Ask before you raise the version of a project that other people work on: once they open it, their editors have to match.

## C# in Godot

- Node classes are `partial`.
- Names that are passed as text, such as in `Call` or `Get`, keep the spelling of the engine: `"move_and_slide"`, not `"MoveAndSlide"`. The generated `MethodName`, `PropertyName` and `SignalName` classes avoid the question.
- There is no web export for C# projects.
