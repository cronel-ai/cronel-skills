---
name: godot
description: Writes and fixes GDScript, scenes and exports for the Godot version that is installed, and proves the change with a run without a window. Use it when you work on a Godot game or tool, when a signal never fires, an exported value is ignored, or the exported game behaves differently from the editor.
license: MIT
metadata:
  version: "1.0"
---

# Godot

Godot reports success in cases where nothing worked, and much GDScript in circulation is for another version. Check the version and read the output.

1. **Find the version:** `config/features` in `project.godot`, and `godot --version`. **Before you upgrade a project or use code that you remember from Godot 3, read `references/versions.md`.** Look up each class or method this project does not use yet. The installed editor lists its own API, with names, parameters and return types:
   ```
   mkdir -p /tmp/godot-api && godot --headless --doctool /tmp/godot-api
   ```
2. **Import first on a fresh checkout:** `godot --headless --import`. The `.godot/` folder is not in version control; the `.import` files next to the assets belong there.
3. **Write types, and know where they stop.** `max`, `min`, `clamp` and `abs` return a Variant:
   ```gdscript
   var hit := max(damage, 1)    # error by default: it would be Variant
   var hit := maxi(damage, 1)   # int; maxf for float
   ```
4. **Exported values arrive after the initial values of the variables.**
   ```gdscript
   @export var max_health := 100
   var health := max_health     # 100, even if the scene says 250
   func _ready() -> void:
       health = max_health      # 250
   ```
5. **A resource is loaded once and shared.** `stats.health -= 10` hits every enemy that uses the same file. Give each its own copy in `_ready`: `stats = stats.duplicate()`.
6. **When a signal does not fire,** check in this order: is it connected; does the *mask* of the one that looks contain the *layer* of the other; for a `RigidBody2D` or `RigidBody3D`, is `contact_monitor` on and `max_contacts_reported` above 0? Switch a collision shape off with `set_deferred("disabled", true)`.
7. **Run it without a window.** If the project has a test add-on, use that. Otherwise a small script that `extends SceneTree`, does its checks in `_initialize`, prints `tests: ok` last and ends with `quit()`, or `quit(1)` on a failure:
   ```
   godot --headless --path . --script tests/run.gd --quit-after 600
   ```
   A script error does not change the exit code; only `quit(code)` does. The run has passed only if the last line is there and the output has no `SCRIPT ERROR`.
8. **Before you export, or when only the exported game fails, read `references/export.md`.** `assert()` and everything inside it is gone in a release build.

Movement, timing and looks need a person who plays. Say which of these you did not check.

Done when the scripts load without an error, the run shows the changed behaviour, and each call you added exists in the installed version.
