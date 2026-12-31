SvelteKit 3.7.1 (3.0.0 of 2026-10-01) and Svelte 5.64.0 were the current releases on 2026-12-31; the newest 2.x was 2.70.4 of 2026-11-05 (npm registry).

| Claim | Source | Version | Checked |
|---|---|---|---|
| Settings in `vite.config.js`, `#lib`, renamed modules, `error()`, `redirect` with `external`, `goto` options, `defineParams`, tsconfig, server-only names, cookie path, `fail` status, `handleError` gets all errors, adapters, minimum versions, migration command | https://svelte.dev/docs/kit/migrating-to-sveltekit-3 | 3.7 | 2026-12-31 |
| `defineEnvVars`, private by default, `static`, `schema`; `$env/*` goes away in 4 | https://svelte.dev/docs/kit/environment-variables | 3.7 | 2026-12-31 |
| Layout `load` does not run on every navigation and runs at the same time as the page's; a rejected promise can stop the server | https://svelte.dev/docs/kit/load | 3.7 | 2026-12-31 |
| Check in `handle` by `route.id`; prerendered pages do not pass it; remote functions check for themselves | https://svelte.dev/docs/kit/auth | 3.7 | 2026-12-31 |
| Server modules are shared by all visitors; page components are reused, so use `$derived` | https://svelte.dev/docs/kit/state-management | 3.7 | 2026-12-31 |
| Remote functions are public addresses and an experiment | https://svelte.dev/docs/kit/remote-functions | 3.7 | 2026-12-31 |
| Destructuring, class instances, exporting state | https://svelte.dev/docs/svelte/$state | 5.64 | 2026-12-31 |
| What `$effect` follows; not on the server | https://svelte.dev/docs/svelte/$effect , https://svelte.dev/docs/svelte/best-practices | 5.64 | 2026-12-31 |
| `state_referenced_locally` | https://svelte.dev/docs/svelte/compiler-warnings | 5.64 | 2026-12-31 |
| Svelte 4 style still works and can be mixed | https://svelte.dev/docs/svelte/v5-migration-guide | 5.64 | 2026-12-31 |
| `use:`, `class:` and legacy mode out of date | https://github.com/sveltejs/svelte/blob/main/packages/svelte/CHANGELOG.md | 5.62.0 | 2026-12-31 |
| Holes of 2026-11-25 fixed in 3.4.1, with 2.x in the affected range | https://github.com/sveltejs/kit/security/advisories | 3.4.1 | 2026-12-31 |
