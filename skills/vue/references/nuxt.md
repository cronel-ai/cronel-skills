# Nuxt

Checked with Nuxt 4.7 (December 2026). Nuxt 5 is an alpha; do not use its documentation. Look at `node_modules/nuxt/package.json` first.

## 3 and 4 differ

| | Nuxt 3 | Nuxt 4 |
|---|---|---|
| Pages, components | Project root | `app/`; the old place is still found. `server/` stays in the root |
| `data` | Follows changes inside | Only a new object counts. Replace it, or set `deep: true` |
| No data yet, no error | `null` | `undefined` |
| Calls with the same key | Each has its own state | Share `data`, `error` and `status`, so their options have to agree |
| `pending` with `immediate: false` | `true` before the first request | `false`; look at `status` |

Do not move folders or raise the version on the way to something else.

## Loading data

```ts
const order = await $fetch(`/api/orders/${props.id}`);              // wrong: asked on the server and again in the browser
const { data } = await useFetch(`/api/orders/${props.id}`);         // wrong: stays at the first id
const { data } = await useFetch(() => `/api/orders/${props.id}`);   // right
```

- `useFetch` and `useAsyncData` belong at the top of setup. In a click or a submit use `$fetch`.
- On the server, `useFetch` sends the visitor's cookies to your own API. `$fetch` does not, so on the first load the visitor looks signed out. Inside `useAsyncData` take the function from `useRequestFetch()`.
- Give `useAsyncData` a key of your own inside a composable; the automatic one depends on the place in the code. Put everything that changes the answer into it.
- With `lazy: true`, `await` does not wait when people move between pages. Show the state from `status`.
- `useAsyncData` may run more than once. For something that has to happen once, such as filling a store, use `callOnce`.

## State

```ts
export const cart = ref([]);                          // wrong: one cart for all visitors
export const useCart = () => useState('cart', () => []);  // right
```

Only plain data goes in; functions and class instances cannot travel to the browser. For what has to survive a reload and be known on the server, use `useCookie`, not `localStorage`: reading that during rendering gives a mismatch. The same goes for the time of day and random values. Pinia 4 also needs `@vue/devtools-api` installed.

## Settings

```ts
runtimeConfig: {
  stripeKey: process.env.STRIPE_KEY,  // wrong: fixed when built, and written into the output
  mailKey: '',                        // right: NUXT_MAIL_KEY fills it when the server starts
  public: { apiBase: '' }             // NUXT_PUBLIC_API_BASE, visible to everyone
}
```

- The built server does not read `.env`. Set the variables where it runs.
- Values are converted: `4848e0` arrives as the number 4848. Keep a string with quotes inside the value, `'"4848e0"'`, or declare it with a schema.

## Protecting pages and data

- `app/middleware/` runs in the Vue app. It moves people to the sign-in page and protects no data. Every handler in `server/api/` checks the visitor itself.
- Write `return navigateTo('/login')`. Without `return` the page goes on loading.
- Do not rest access rights on `routeRules`; several holes of 2026 were ways around them.

## Server code

From 4.6, import the helpers from `nuxt/server`; `defineHandler` is there from 4.7. The names that come without an import belong to an older library and expect another event, so do not mix the two in one file. In an older app, or one that uses `defineEventHandler` throughout, stay with that. Check input with `readValidatedBody`.

## Holes

Below 4.7.0 there are published ones. The advisories name no fixed version of Nuxt 3; its last release was 3.21.11 in August 2026. Tell the person, and let them decide when to move.
