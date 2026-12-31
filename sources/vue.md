Vue 3.5.48, Nuxt 4.7.1 and Pinia 4.1.1 were the current releases on 2026-12-31; Vue 3.6 was a release candidate, Nuxt 5 an alpha (npm registry).

| Claim | Source | Version | Checked |
|---|---|---|---|
| Destructured props follow from 3.5, and are values when handed on; missing Boolean props are `false` | https://vuejs.org/guide/components/props.html | 3.5 | 2026-12-31 |
| `ref` as the main way; what cuts the link of `reactive` | https://vuejs.org/guide/essentials/reactivity-fundamentals.html | 3.5 | 2026-12-31 |
| `onWatcherCleanup` before any `await`, `onCleanup`, watchers made later are not stopped | https://vuejs.org/guide/essentials/watchers.html | 3.5 | 2026-12-31 |
| Composables return refs, are called synchronously; `<script setup>` may `await` | https://vuejs.org/guide/reusability/composables.html | 3.5 | 2026-12-31 |
| `onMounted` has to be registered synchronously | https://vuejs.org/guide/essentials/lifecycle.html | 3.5 | 2026-12-31 |
| Default of `defineModel` goes out of step with the parent | https://vuejs.org/guide/components/v-model.html | 3.5 | 2026-12-31 |
| Module state is shared between requests; hydration mismatch | https://vuejs.org/guide/scaling-up/ssr.html | 3.5 | 2026-12-31 |
| The component is reused when only a parameter changes | https://router.vuejs.org/guide/essentials/dynamic-matching.html | 5.7 | 2026-12-31 |
| `storeToRefs`, `callOnce` with a store, `@vue/devtools-api` | https://pinia.vuejs.org/ssr/nuxt.html | 4.1 | 2026-12-31 |
| Differences between Nuxt 3 and 4; moving to `nuxt/server` | https://nuxt.com/docs/4.x/getting-started/upgrade | 4.7 | 2026-12-31 |
| Double request of `$fetch`, cookies, keys, shared state, `lazy`, side effects | https://nuxt.com/docs/4.x/getting-started/data-fetching | 4.7 | 2026-12-31 |
| A new page for a changed path parameter, not for a query | https://github.com/nuxt/nuxt/blob/4.x/packages/nuxt/src/pages/runtime/utils.ts | 4.7 | 2026-12-31 |
| Address as a getter; where `useFetch` may be called | https://nuxt.com/docs/4.x/api/composables/use-fetch | 4.7 | 2026-12-31 |
| `callOnce` | https://nuxt.com/docs/4.x/api/utils/call-once | 4.7 | 2026-12-31 |
| `useState`, only plain data | https://nuxt.com/docs/4.x/getting-started/state-management | 4.7 | 2026-12-31 |
| `localStorage`, time and random values | https://nuxt.com/docs/4.x/guide/best-practices/hydration | 4.7 | 2026-12-31 |
| Settings: `NUXT_` names, build time, `.env`, conversion, schema | https://nuxt.com/docs/4.x/guide/going-further/runtime-config | 4.7 | 2026-12-31 |
| Route middleware runs in the Vue app; return `navigateTo` | https://nuxt.com/docs/4.x/directory-structure/app/middleware | 4.7 | 2026-12-31 |
| `nuxt/server`, `readValidatedBody` | https://nuxt.com/docs/4.x/guide/going-further/server-imports | 4.6 and 4.7 | 2026-12-31 |
| Holes, ways around route rules, no fixed version for 3 | https://github.com/nuxt/nuxt/security/advisories | 4.7.0 | 2026-12-31 |
