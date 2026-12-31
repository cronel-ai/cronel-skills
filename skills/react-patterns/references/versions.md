# What changed in React 19

Look at the installed version before you use any of this. In a framework the version may come with the framework.

| Since | New | Instead of |
|---|---|---|
| 19.0 | `ref` is a normal prop | `forwardRef`, which will go away later |
| 19.0 | `<ThemeContext value={…}>` | `<ThemeContext.Provider value={…}>` |
| 19.0 | `useActionState`, `useOptimistic`, `<form action={fn}>` | Hand-made pending and error state |
| 19.0 | `use(promise)`, `use(Context)`, also inside an `if` | |
| 19.0 | `<title>` and `<meta>` in any component | A head library |
| 19.2 | `useEffectEvent`, `<Activity>` | A ref that holds the newest callback; `display: none` by hand |
| 19.3 | `use(browser())` from `react-dom` | A `mounted` flag |
| 19.3 | `<ViewTransition>`, stable | An animation library for simple enter and leave |
| 19.3 | A server component may render a context that a client file exports | A provider component that only passes a value on |

## Easy to get wrong

- **`useActionState` puts calls in a line.** Two quick clicks mean two submissions, one after the other. If one throws, the waiting ones are dropped. Disable the button on `isPending`, and make the server accept the same request twice.
- **`<form action={fn}>` clears the fields** that React does not control when `fn` finishes, also when it returned a validation error. See the `forms` skill.
- **After an `await` inside a transition**, state updates need their own `startTransition`.
- **`<Activity mode="hidden">` stops effects but keeps the DOM.** A video goes on playing. Pause it in a layout effect's cleanup.
- **`useOptimistic` falls back** to the real value when the action ends. If the real value was not refreshed, the change seems to be undone.
- A server function that an app calls for reading runs one at a time and is not cached. Load data in a server component.

## React Compiler

Version 1.0 is stable. It is a build step and is off until the project turns it on.

- See that it works: React DevTools marks compiled components with a "Memo" badge.
- Removing old `useMemo` or `useCallback` can change behaviour, above all when an effect depends on the value. Leave them, or test each one.
- Keep a manual `useMemo` when an effect has to run only on a real change.
- It keeps results inside components and hooks. A slow function called from ten components still runs ten times; cache that one yourself.
- Some libraries return objects that change in place, so a memoised screen stops updating; the lint rule `incompatible-library` names them (`watch()` of react-hook-form and `useReactTable` of TanStack Table are two). Use a hook that returns the value (`useWatch`), or opt the component out with the `"use no memo"` directive and a comment.
- A new compiler version can group values differently. Pin the exact version when the project has few tests.

`eslint-plugin-react-hooks` 7 contains the compiler's rules, and they are useful without the compiler as well. After an upgrade, old code may fail lint with `set-state-in-effect`, `refs` or `purity`. These usually point at real bugs. Fix the code; do not turn off the rule for the whole project.
