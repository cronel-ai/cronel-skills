# Unity versions

Checked on 2026-12-31 with the documentation of 6.7. The number in `ProjectVersion.txt` starts with 6000: `6000.3` is Unity 6.3, `6000.7` is 6.7. Read the upgrade guide for every version between the old and the new one.

## Calls from memory

| Old | Now |
|---|---|
| `rigidbody.velocity`, `drag`, `angularDrag` | `linearVelocity`, `linearDamping`, `angularDamping` |
| `rigidbody2D.isKinematic = true` | `bodyType = RigidbodyType2D.Kinematic` |
| `FindObjectOfType<T>()` | `FindAnyObjectByType<T>()` |
| `FindObjectsOfType<T>()` | `FindObjectsByType<T>()`; before 6.4 it needs a `FindObjectsSortMode` |
| `FindFirstObjectByType<T>()` | Deprecated from 6.4: `FindAnyObjectByType<T>()` |
| `GetInstanceID()` | Deprecated in 6.4, an error from 6.5: `GetEntityId()` |
| `Input.GetKey` and the rest of `Input` | The legacy input manager. Use it only if the project does; new projects use the Input System package. |

A search through the scene is slow and depends on what is loaded. A serialized reference is better where you can set one.

## Static state between plays

From 6.6, entering Play mode reloads the scene but not the code. Up to 6.5 the code was reloaded too, unless the project had switched that off. Player builds are not affected, so an error of this kind shows only in the Editor.

From 6.5:

```csharp
using Unity.Scripting.LifecycleManagement;

public static partial class Score          // partial is required
{
    [AutoStaticsCleanup] static int points;
}
```

Every version:

```csharp
[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
static void ResetStatics() { points = 0; Changed = null; }
```

Reset static events too, or old listeners are called again. Do not switch the reload back on for the whole project to repair one class.

## What is saved with a scene

- Public fields and fields with `[SerializeField]`, of supported types. Properties are not, except through `[field: SerializeField]`.
- A `Dictionary` with `[SerializeField]` is saved from 6.6. Before that it is silently left out: use a list of key and value.
- Arrays of arrays, and collections directly inside collections, are not saved. Wrap the inner one in a serializable class.

## Changes that surprise

- **6.5:** the Editor log moved to `Logs/Editor.log` in the project. The Built-In Render Pipeline is deprecated, and still maintained through 6.7. Do not move a project to another pipeline as part of another task.
- **6.6:** Cinemachine 3 is part of the engine. A project with Cinemachine 2 is moved to another API, so plan that as its own piece of work.
- **6.7:** for a project linked to Unity's cloud, collection of diagnostics is on by default. Tell the person, who may have to mention it in their privacy notice.

## Physics callbacks

2D and 3D are separate. `OnCollisionEnter` is never called for a `Collider2D`; that needs `OnCollisionEnter2D(Collision2D other)`. A misspelled callback gives no error. Collision callbacks also reach a script that is disabled.
