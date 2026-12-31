---
name: vue
description: Writes Vue 3 components and Nuxt pages whose values keep following their source, with late answers thrown away and nothing shared between visitors. Use it when you work on .vue files or a Nuxt app, a watcher does not fire, a page keeps showing the old record, data loads twice, or the console reports a hydration mismatch.
license: MIT
metadata:
  version: "1.0"
---

# Vue

Vue goes wrong quietly. When the link between a value and its source is cut, the page shows the first value for ever and nothing complains. The cuts look like ordinary JavaScript.

1. **Look first:** the version in `node_modules/vue/package.json`, whether `nuxt` is there, and how the neighbours are written. A component in the Options API stays in it. In a Nuxt app, read `references/nuxt.md` before you load data, keep state, read settings or protect a page.
2. **Hand on a getter, not a value.** From 3.5 a prop taken out of `defineProps` follows the parent inside its own component; before 3.5 it stands still, so keep `props.id` there. Handing it on cuts the link in every version:
   ```ts
   const { id } = defineProps<{ id: string }>();
   watch(id, load);         // wrong: a plain string
   watch(() => id, load);   // right
   useOrder(() => id);      // right, if useOrder reads it with toValue()
   ```
   The same goes for a field of a reactive object, `state.count`.
3. **Use `ref` for state.** A `reactive` object loses its link when you replace it or take fields out. A composable returns a plain object of refs. Take values out of a Pinia store with `storeToRefs`.
4. **Throw late answers away.** Two quick changes send two requests, and the first may answer last:
   ```ts
   watch(() => id, async (newId) => {
     const request = new AbortController();
     onWatcherCleanup(() => request.abort()); // from 3.5, and before any await
     order.value = await getOrder(newId, request.signal);
   });
   ```
   Before 3.5 use `onCleanup`, the third argument. Do not show the cancelled request as an error.
5. **Register before you wait.** After an `await` in a plain function, `onMounted` and composables no longer find their component, and a watcher made in a callback goes on after the component is gone. Only the top level of `<script setup>` may `await` first.
6. **The same route with another id is the same component.** From `/orders/1` to `/orders/2`, Vue Router does not run setup and `onMounted` again. Watch the parameter. Nuxt does make a new page for a path parameter, but not for `?page=2`.
7. **Know the quiet defaults.** A Boolean prop that is not given is `false`, not `undefined`. `defineModel({ default: 1 })` shows 1 while the parent still has `undefined`; set the start value in the parent.
8. **On a server, a `ref` at the top of a module is shared by all visitors.** Create state for each request.

Done when the type check and the production build pass, the page follows when you change the prop or the address in the running app, and the console shows no warning from Vue.
