# Exporting a Godot game

Checked on 2026-12-31 with Godot 4.8.

## Build it

```
godot --headless --path . --export-release "Linux" build/game.x86_64
```

- The name has to match a preset in `export_presets.cfg`, and the export templates of the same version have to be installed. If there are none, ask the person to install them in the editor.
- The output path counts from the project folder, not from where you stand. The folder has to exist.
- Start the exported file and read its output. An export that ends without an error does not show that the game starts.

## What is different in the exported game

- **`assert()` is gone, with everything inside it.**
  ```gdscript
  assert(load_save() == OK)      # release: the save is never loaded

  var result := load_save()      # runs in both
  assert(result == OK)
  ```
- **Files that are not resources are missing.** Add `*.json`, `*.txt` or `*.csv` to the filter for non-resource files in the preset. In the editor they are found without it, so this shows up late.
- **`res://` is read only.** Saves, settings and logs go to `user://`.
- **Upper and lower case count inside the exported pack.** On Windows and macOS, loading `player.tscn` finds `Player.tscn` while you work in the editor, and fails after the export.
- Files and folders that start with a dot are left out.

If something fails only after the export, export once with `--export-debug` and compare the output of both.

## Secrets

`export_presets.cfg` belongs in version control. `.godot/export_credentials.cfg` does not: it holds the passwords and keys. Projects from Godot 3 and 4.0 may still have secrets in `export_presets.cfg`; look before you commit it. On a build server, hand them over as environment variables.

## Web

- Only the Compatibility renderer, and no C#.
- Without thread support, any web server will do. With it, the page needs the two headers for cross-origin isolation, and a host that lets you set them.
- Sound is played as samples by default: effects on audio buses and generated sound do not work. Setting the playback type to Stream brings them back, with more delay.
- Test it through a web server. Opening the file directly does not work.

## Signing and stores

Signing, notarising and uploading use the person's own accounts. Prepare the preset, name what is missing, and let them do these steps.
