# Unity from the command line

Checked on 2026-12-31 with the documentation of 6.7.

Use the Editor of exactly the version in `ProjectVersion.txt`. Another version upgrades the project, and that is hard to take back. If it is not installed, say so and stop. With Unity Hub on macOS the program is usually at `/Applications/Unity/Hub/Editor/<version>/Unity.app/Contents/MacOS/Unity`.

## Compile

```
"$UNITY" -batchmode -quit -projectPath . -logFile compile.log
```

Search the log for `error CS`. The first run on a fresh checkout imports every asset and can take long.

## Tests

```
"$UNITY" -batchmode -projectPath . -runTests -testPlatform EditMode \
  -testResults results.xml -logFile tests.log
```

- **Leave `-quit` out.** With it, the Editor stops before the tests have finished.
- `-testPlatform` takes `EditMode`, `PlayMode` or a build target. Without it, only the edit mode tests run.
- `-testFilter "Inventory"` runs some of the tests, by name or regular expression.
- **Read `results.xml`.** Check that the number of tests is not 0. If the file is missing, the project did not compile or the Editor did not start; the log says which. Delete the old file before each run.

Edit mode tests are for logic that needs no running game, so put rules and numbers in plain C# classes. Use play mode tests for what needs frames, physics or a scene.

## Your own step

```
"$UNITY" -batchmode -quit -projectPath . -executeMethod Build.Linux -logFile build.log
```

The method is static, in a class inside a folder named `Editor`. An exception ends the Editor with exit code 1. A failed build does not throw by itself: look at `report.summary.result` and call `EditorApplication.Exit(1)`.

## Traps

- One project can be open in one Editor only. If it is open on the person's screen, ask.
- In batch mode, outdated calls are not rewritten unless you pass `-accept-apiupdate`. That changes source files, so commit first.
- `-ignorecompilererrors` hides what you are looking for.
- `Library/` is a cache of this computer and stays out of version control. `Assets/`, `Packages/` and `ProjectSettings/` belong in it.
- Activating a licence and signing need the person's account. Leave both to them.
