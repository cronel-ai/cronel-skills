---
name: unity
description: Writes and fixes C# scripts, assets and builds for the Unity version a project uses, and proves the change with a compile and tests from the command line. Use it when you work on a Unity project, when references in the Inspector are lost, static values survive between plays, or calls from memory no longer compile.
license: MIT
metadata:
  version: "1.0"
---

# Unity

Much of a Unity project lives in assets that the compiler does not check, and the API changes between 6.x releases. Know the version and protect the references.

1. **Read the version** in `ProjectSettings/ProjectVersion.txt` and the packages in `Packages/manifest.json`. See which input system and render pipeline the project uses, and stay with them. **Before you use a call from memory or raise the version, read `references/versions.md`.** Look up each call that is new to this project in the Scripting API of that version.
2. **Move an asset together with its `.meta` file.** The file holds the id that scenes and prefabs point to; without it, those references break. Commit both.
3. **Keep the data when you rename a serialized field:**
   ```csharp
   [SerializeField] int hp;                                      // was "health": the saved values are lost
   [FormerlySerializedAs("health")] [SerializeField] int hp;     // the values stay
   ```
4. **Compare Unity objects with `== null`.** A destroyed object is equal to null for Unity but not for C#, so `?.` and `??` let it through:
   ```csharp
   target?.TakeDamage(1);                       // still called after Destroy(target)
   if (target != null) target.TakeDamage(1);
   ```
   `Destroy` takes effect after the current Update loop, not on the next line.
5. **Reset static state.** From Unity 6.6, static fields and events keep their values between plays by default. Older projects can have the same setting. `references/versions.md` shows the reset for each version.
6. **End what you start.** Unsubscribe in `OnDisable` what you subscribed in `OnEnable`. Setting `enabled = false` does not stop coroutines. Give an `Awaitable` the `destroyCancellationToken`, and await it once only: instances are reused.
7. **Compile and test from the command line.** Before you do, read `references/command-line.md`. An Editor that has the project open blocks this; ask the person to close it, and do not end the process yourself.
8. **Do not edit scenes and prefabs as text** beyond one plain value. For more, write a small Editor script, or tell the person exactly what to set in the Inspector.

Movement, timing and looks need a person who plays. Say which of these you did not check, and which references still have to be set by hand.

Done when the project compiles without errors, the results file shows the tests that ran and passed, and every moved or new asset has its `.meta` file.
