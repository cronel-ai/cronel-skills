# SvelteKit 3

Checked with SvelteKit 3.7 and Svelte 5.64 (December 2026). Not for a project on 2, unless you were asked to move it.

## Names that changed

| In 2 | In 3 |
|---|---|
| `svelte.config.js` | Gone. Everything goes to `sveltekit({ … })` in `vite.config.js`; what was under `kit` moves one level up |
| `$lib/x` | `#lib/x.js`, with the file extension. You declare it yourself, see below |
| `$app/stores`, `$page` | `$app/state`, `page` without the dollar sign |
| `$app/environment` | `$app/env` |
| `$env/static/…`, `$env/dynamic/…` | Out of date, gone in 4. Now `$app/env/private` and `$app/env/public` |
| `base`, `assets`, `resolveRoute` | `resolve('/blog/[slug]', { slug })`, `asset('foo.png')`; only route ids begin with `/` |
| `error(404, { message, code })` | `error(404, message, { code })` |
| `goto(url, { noScroll, keepFocus, replaceState, invalidateAll })` | `{ reset: false, replace, refreshAll }` |
| `pushState`, `replaceState` | `goto(url, { shallow: true, state })` |
| `invalidateAll()` | `refreshAll()` |
| `json(x)`, `text(x)` | `Response.json(x)`, `new Response(x)` |
| Files in `src/params/` | One `src/params.ts` with `defineParams` |
| `csrf.checkOrigin: false` | `csrf.trustedOrigins: ['https://…']` |
| `extends: "./.svelte-kit/tsconfig.json"` | `extends: "$app/tsconfig"`, with your own `include` and `exclude` |

```json
"imports": { "#lib": "./src/lib/index.js", "#lib/*": "./src/lib/*" }
```

This goes in `package.json`.

## Environment variables

Each one is declared, and private unless you say otherwise:

```ts
// src/env.ts
import { defineEnvVars } from '@sveltejs/kit/env';

export const variables = defineEnvVars({
  DATABASE_URL: {},
  SHOP_NAME: { public: true }
});
```

```ts
import { DATABASE_URL } from '$app/env/private';
```

They are read when the app starts. `static: true` writes the value into the build instead. With a `schema` the app refuses to start on a bad value.

## Same name, other behaviour

- `handleError` now also gets the errors you made with `error()`. A hook that reports every call to a monitor will suddenly report each 404.
- Enhanced form actions answer with the status given to `fail()`, no longer with 200. Tests that look at it break.
- Every folder called `server`, outside `src/routes` and `static`, and every file with `server` as a part of its name is server-only. A `server.ts` that the browser used stops working.
- A cookie without `path` is valid for the whole site.
- `goto()` rejects addresses that are not a route of the app.
- A link to the page you are on loads its data again.
- Behind a proxy, set `paths.origin`, or form posts can be refused.
- Remote functions are still an experiment behind two settings. Each is a public address: check the input with a schema and the visitor inside the function. `event.url`, `params` and `route` throw in a query. Form controls need `{...form.fields.title.as('text')}`.

## Old forms in Svelte 5

Out of date since 5.62, still working: `use:action` (now `{@attach …}`), `class:` (now an object or array in `class`), components in the Svelte 4 style. The compiler warns. Use the new form in new code. Do not turn a small change into a conversion.

## Moving from 2 to 3

Ask first; this touches almost every file.

1. Go to the newest 2.x and clear its warnings about old names.
2. Check the floor: Node 22.17, TypeScript 6, Svelte 5.57.1, Vite 8.0.12, and an adapter for 3. `adapter-vercel` no longer runs on the edge; `adapter-cloudflare` no longer fills `platform`.
3. Start from a clean working tree. The official migration is `npx sv migrate sveltekit-3`; it downloads a tool, so ask before you run it. Read every line it changed or marked.
4. Look by hand for what it cannot know: the behaviours above, tests that expect 200, CI and Docker files that name `svelte.config.js`.

The holes published on 25 November 2026 are fixed in 3.4.1. The newest 2.x, 2.70.4, is older than that. Tell the person; the date of the move is their choice.
