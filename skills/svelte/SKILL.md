---
name: svelte
description: Writes Svelte 5 components and SvelteKit routes in the form of the installed version, with checks that protect the data and values that follow their source. Use it when you work on .svelte files or SvelteKit routes, a value on the page stays old, a page behind a sign-in leaks, or you move to SvelteKit 3.
license: MIT
metadata:
  version: "1.0"
---

# Svelte and SvelteKit

SvelteKit 3 came out in October 2026 and moved the configuration, the import names and the environment variables. Much of what is right in 2 breaks in 3, and the other way round.

1. **Look at the versions first,** in `node_modules/svelte/package.json` and `node_modules/@sveltejs/kit/package.json`:

   | | SvelteKit 2 | SvelteKit 3 |
   |---|---|---|
   | Settings | `svelte.config.js` | `sveltekit({ … })` in `vite.config.js` |
   | Own modules | `$lib/date` | `#lib/date.js` |
   | Secrets | `$env/static/private` | `src/env.ts`, `$app/env/private` |
   | Leaving the site | `redirect(303, url)` | `redirect(303, url, { external: true })` |

   Stay with the version and the style you find. A component that uses `export let` and `$:` still works in Svelte 5; do not convert it on the way. Before you write routes or settings in 3, or move to it, read `references/sveltekit-3.md`.
2. **Check rights where the data is read.** A layout's `load` does not run on every navigation, and it runs at the same time as the page's. Check in `handle` in `hooks.server`, by `event.route.id` and not by the path, or in each `+page.server` load. Form actions, `+server` files and remote functions can each be called directly. Prerendered pages never pass `handle`; nothing private belongs in them.
3. **Keep nothing about a visitor in a server module.** A `let user`, or shared `$state` in a `.svelte.js` file, is one value for everybody. Use `event.locals` and what `load` returns.
4. **Derive from props and `data`.** Going from one article to the next keeps the same component:
   ```svelte
   let { data } = $props();
   const minutes = data.words / 250;            // wrong: stays at the first article
   const minutes = $derived(data.words / 250);  // right
   ```
5. **`$effect` is for the world outside Svelte,** not for computing values. It does not run on the server. It follows only what it reads before the first `await` or timer.
6. **Know what `$state` does not cover.** Values taken out by destructuring stand still. Instances of your own classes are not watched; put `$state` on their fields. A module cannot export a `$state` that is assigned again; export an object and change its fields.
7. **Give a streamed promise a `catch`.** When `load` returns one that fails early, it can stop the server: `comments.catch(() => {})`.
8. **`redirect()` and `error()` work by throwing.** Call them outside `try`.

Done when the project's `svelte-check` shows no new warning (`state_referenced_locally` is point 4), the production build passes, a click from one page to the next of the same route shows the new data, and each protected address refuses a request without a session.
