| Claim | Source | Version | Checked |
|---|---|---|---|
| State of each version | https://docs.godotengine.org/en/stable/about/release_policy.html | 4.8, December 2026 | 2026-12-31 |
| `config/features` holds the version of the project | https://github.com/godotengine/godot/blob/4.8-stable/core/config/project_settings.cpp | 4.8 | 2026-12-31 |
| `--doctool`, `--import`, `--script`, `--quit-after`, export commands; relative export path | https://docs.godotengine.org/en/4.8/tutorials/editor/command_line_tutorial.html | 4.8 | 2026-12-31 |
| `--doctool` with a path needs an existing folder and writes the API there | https://github.com/godotengine/godot/blob/4.8-stable/main/main.cpp | 4.8 | 2026-12-31 |
| `.godot/` stays out of version control | https://docs.godotengine.org/en/4.8/tutorials/best_practices/version_control_systems.html | 4.8 | 2026-12-31 |
| `.import` files are committed | https://docs.godotengine.org/en/4.8/tutorials/assets_pipeline/import_process.html | 4.8 | 2026-12-31 |
| `max`, `min`, `clamp`, `abs` return Variant; `maxi`, `maxf` | https://docs.godotengine.org/en/4.8/classes/class_@globalscope.html | 4.8 | 2026-12-31 |
| Inferring a type from a Variant is an error by default | https://github.com/godotengine/godot/blob/4.8-stable/modules/gdscript/gdscript_warning.h | 4.8 | 2026-12-31 |
| Exported values are set after the initial values and before `_ready` | https://docs.godotengine.org/en/4.8/tutorials/scripting/gdscript/gdscript_basics.html | 4.8 | 2026-12-31 |
| A resource is loaded once and shared | https://docs.godotengine.org/en/4.8/tutorials/scripting/resources.html | 4.8 | 2026-12-31 |
| `duplicate`, `duplicate_deep` | https://docs.godotengine.org/en/4.8/classes/class_resource.html | 4.8 | 2026-12-31 |
| Layer is where a body is, mask is what it looks for | https://docs.godotengine.org/en/4.8/tutorials/physics/physics_introduction.html | 4.8 | 2026-12-31 |
| `body_entered` needs `contact_monitor` and `max_contacts_reported` | https://docs.godotengine.org/en/4.8/classes/class_rigidbody3d.html | 4.8 | 2026-12-31 |
| `disabled` is changed with `set_deferred` | https://docs.godotengine.org/en/4.8/classes/class_collisionshape2d.html | 4.8 | 2026-12-31 |
| `quit(exit_code)` with 0 as the default; `_initialize` | https://docs.godotengine.org/en/4.8/classes/class_scenetree.html, https://docs.godotengine.org/en/4.8/classes/class_mainloop.html | 4.8 | 2026-12-31 |
| A running script's errors do not set the exit code (read in the source, not run) | https://github.com/godotengine/godot/blob/4.8-stable/main/main.cpp, https://github.com/godotengine/godot/blob/4.8-stable/scene/main/scene_tree.cpp | 4.8 | 2026-12-31 |
| The text `SCRIPT ERROR` in the output | https://github.com/godotengine/godot/blob/4.8-stable/core/io/logger.cpp | 4.8 | 2026-12-31 |
| `assert` and the code inside it run only in debug builds | https://docs.godotengine.org/en/4.8/classes/class_@gdscript.html | 4.8 | 2026-12-31 |
| Names that changed from 3 to 4, `Tween` node removed | https://docs.godotengine.org/en/4.8/tutorials/migrating/upgrading_to_godot_4.html | 4.8 | 2026-12-31 |
| `velocity` is per second and not multiplied by `delta`; `move_and_slide` belongs in `_physics_process` | https://docs.godotengine.org/en/4.8/classes/class_characterbody2d.html | 4.8 | 2026-12-31 |
| Changes in 4.5, 4.6, 4.7 and 4.8 | https://docs.godotengine.org/en/4.8/tutorials/migrating/index.html (one page for each version) | 4.8 | 2026-12-31 |
| Export filters, credentials file, dot files | https://docs.godotengine.org/en/4.8/tutorials/export/exporting_projects.html | 4.8 | 2026-12-31 |
| `res://` is likely read only at run time | https://docs.godotengine.org/en/4.8/tutorials/io/data_paths.html | 4.8 | 2026-12-31 |
| The pack is case-sensitive | https://docs.godotengine.org/en/4.8/tutorials/best_practices/project_organization.html | 4.8 | 2026-12-31 |
| Keystore options from environment variables | https://docs.godotengine.org/en/4.8/tutorials/export/exporting_for_android.html | 4.8 | 2026-12-31 |
| Web: renderer, threads and headers, sound playback, no C# | https://docs.godotengine.org/en/4.8/tutorials/export/exporting_for_web.html | 4.8 | 2026-12-31 |
| C#: `partial`, names passed as text, .NET 10 | https://docs.godotengine.org/en/4.8/tutorials/scripting/c_sharp/c_sharp_basics.html | 4.8 | 2026-12-31 |

Not run: there was no Godot editor on the machine this was written on. Order of checks, "one minor version at a time" and the last printed line are advice, not facts from the documentation.
