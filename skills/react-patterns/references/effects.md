# Effects, wrong and right

**Copying or calculating**
```jsx
const [visible, setVisible] = useState([]);
useEffect(() => setVisible(items.filter(isOpen)), [items]);   // wrong: one render with old rows

const visible = items.filter(isOpen);                          // right
```
If it is slow and you have measured that, `useMemo`, or nothing when the compiler is on.

**Resetting when a prop changes.** An effect that clears the fields first shows the old user's text for one paint. Give the component a `key`, and React starts it again with its first state.

**Something the person did**
```jsx
useEffect(() => { if (order.sent) toast("Sent"); }, [order.sent]); // wrong: also after a reload
async function onSend() { await send(order); toast("Sent"); }       // right
```
A chain of effects that set each other's state renders once per link. Set everything in the one handler.

**Loading, when there is no library**
```jsx
useEffect(() => {
  const ctrl = new AbortController();
  loadUser(id, ctrl.signal)
    .then(user => { if (!ctrl.signal.aborted) setResult({ id, user }); })
    .catch(error => { if (!ctrl.signal.aborted) setResult({ id, error }); });
  return () => ctrl.abort();
}, [id]);
const loading = result?.id !== id;
```
Storing the `id` with the answer means no `setLoading(true)` in the effect, which the lint rule `set-state-in-effect` reports, and no old user under a new name.

**A value that only the browser knows** (time zone, `localStorage`). `typeof window !== "undefined"` while rendering gives a hydration mismatch. From React 19.3:
```jsx
import { Suspense, use } from "react";
import { browser } from "react-dom";
function Zone() { use(browser()); return Intl.DateTimeFormat().resolvedOptions().timeZone; }
<Suspense fallback="…"><Zone /></Suspense>
```
Without a `Suspense` above it, server rendering fails. Before 19.3, use `useSyncExternalStore` with a server value, or set state in an effect.

**Reading the newest value without starting again.** From 19.2:
```jsx
const onMessage = useEffectEvent(msg => { if (!muted) play(msg); });
useEffect(() => {
  const socket = connect(roomId, m => onMessage(m));
  return () => socket.close();
}, [roomId]);
```
Call it only from effects in the same component, and leave it out of the dependency list. Do not use it to silence the dependency rule: a value that should start the effect again belongs in the list.

## It runs twice in development

Strict Mode mounts, cleans up and mounts again, to show a missing cleanup. Fix the cleanup. A `useRef` flag that blocks the second run hides the same bug, which then appears when someone leaves the page and comes back. A request that must happen once, such as a purchase, belongs in a handler.

## An endless loop

An effect that sets state and depends on an object made while rendering. Depend on the plain values inside it (`[options.page]`), or make the object inside the effect.

## Suspense and loading

`Suspense` does not notice a request that starts in an effect or a handler. It works with a framework loader, `lazy`, or a promise read with `use`. Do not create that promise while rendering a client component: every try makes a new one and the fallback never leaves. Create it in a server component or a cache.
