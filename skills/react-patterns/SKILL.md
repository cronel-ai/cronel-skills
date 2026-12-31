---
name: react-patterns
description: Writes React components without needless effects, copied state, request races and unstable keys, and follows what the installed React version and the React Compiler expect. Use it when you write or fix a component or hook, reach for useEffect, or see flicker, stale data, lost input or too many re-renders.
license: MIT
metadata:
  version: "1.0"
---

# React patterns

Most React bugs come from storing something that could be calculated, and then repairing it with an effect.

1. **Look first:** the React version (19.3 is current in December 2026), whether React Compiler is on (`babel-plugin-react-compiler`, or `reactCompiler` in the framework's config), how the project loads data, and whether `eslint-plugin-react-hooks` runs.
2. **Before each `useEffect`, name the thing outside React that it keeps in step:** a socket, a timer, a map widget, a browser event. Without a name, it is not an effect:

   | You want to | Do this |
   |---|---|
   | Filter, sum, look up | Calculate it while rendering |
   | Start fresh when `userId` changes | `<Profile key={userId} />` |
   | React to a click or submit | Do it in the handler |
   | Tell the parent | Call its callback in the same handler |
   | Load data | The framework's loader or the query library in use |
   | Read a store outside React | `useSyncExternalStore` |

   Wrong and right code for each: `references/effects.md`.
3. **Store the id, not the object.** `selectedId` with `items.find(...)` stays right when the list reloads. A copied `selected` shows old data.
4. **Expect answers out of order.** If the project really loads in an effect, ignore the late answer in the cleanup, and handle the error.
5. **Give each component one place and each row one key.** A component defined inside another is a new type on every render: its input loses focus and its state. The index as key moves state to the wrong row after an insert or a sort.
6. **Memoise only with a reason.** With the compiler on, write plain code and add no new `useMemo` or `useCallback`; leave the old ones. It skips a component that breaks the rules of React and tells you only through the lint rules, so fix those findings.
7. **Context re-renders every reader when its value changes.** Split values that change at different speeds. Without the compiler, `value={{ user, logout }}` is new on each render.
8. **With server components, `'use client'` marks a border.** Everything that file imports goes to the browser too. Put it on the small interactive part and pass server content in as `children`. Send only the fields that are shown; props are readable in the page.

**With React 19, read `references/versions.md`** before you write a form action, pass a `ref` or add a library for something new: it lists what is built in now.

Do not rewrite working components to newer style unless asked.

Done when the hooks lint passes with no rule switched off, no new effect lacks an outside partner, and you have tried quick clicks, a slow answer and going back.
