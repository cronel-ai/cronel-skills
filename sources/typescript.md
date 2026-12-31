| Claim | Source | Version | Checked |
|---|---|---|---|
| Current version; the new programming interface of 7.1 | https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/ | 7.1.2 | 2026-12-31 |
| Go rewrite, new defaults, removed options, 7.0 without an interface, side-by-side install with `tsc6` | https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/ | 7.0 | 2026-12-31 |
| `types` is `[]`, `rootDir`, TS5112, `ignoreDeprecations` | https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/ | 6.0 | 2026-12-31 |
| typescript-eslint needs TypeScript 6 or older as `typescript`; range `>=4.8.4 <6.1.0` | https://typescript-eslint.io/users/dependency-versions , npm registry entry of typescript-eslint | 8.79.0 | 2026-12-31 |
| Peer ranges: ts-jest 29.4.16 `<7`, typedoc 0.28.20 up to `6.0.x`, @astrojs/check 0.9.12 `^5 \|\| ^6`, svelte-check 4.8.2 `^7.1.0` allowed, @angular/compiler-cli 22.3.4 `>=6.0 <6.1` | npm registry entries, https://angular.dev/reference/versions | as named | 2026-12-31 |
| vue-tsc loads `typescript/lib/tsc`, which 7 does not export; its range is only `>=5.0.0` | https://github.com/vuejs/language-tools/blob/master/packages/tsc/index.ts , npm registry entry of vue-tsc | 3.4.5 | 2026-12-31 |
| `module: preserve` implies `moduleResolution: bundler`; `nodenext` implies its own | https://www.typescriptlang.org/docs/handbook/modules/reference.html | current | 2026-12-31 |
| Members of `strict`; `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`, `verbatimModuleSyntax`, `erasableSyntaxOnly` | https://www.typescriptlang.org/tsconfig/ | current | 2026-12-31 |
| Method syntax is left out of `strictFunctionTypes` | https://www.typescriptlang.org/tsconfig/#strictFunctionTypes | current | 2026-12-31 |
| Guards are inferred, `filter` narrows | https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-5.html | 5.5 | 2026-12-31 |
| `satisfies` | https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html | 4.9 | 2026-12-31 |
| `@ts-expect-error` reports when it is not needed | https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-9.html | 3.9 | 2026-12-31 |
| Exhaustive check with `never`; `typeof null` | https://www.typescriptlang.org/docs/handbook/2/narrowing.html | current | 2026-12-31 |
| `readonly` is shallow and can change through another name; extra fields are checked on literals | https://www.typescriptlang.org/docs/handbook/2/objects.html | current | 2026-12-31 |
| What Node runs without a build, and what it refuses | https://nodejs.org/api/typescript.html | stable since 24.12 and 25.2, on by default since 22.18 | 2026-12-31 |
| Vite does not check types | https://vite.dev/guide/features | current | 2026-12-31 |
| Zod strips unknown keys by default | https://zod.dev/api | 4.6 | 2026-12-31 |
| Unhandled promises are a lint rule | https://typescript-eslint.io/rules/no-floating-promises/ | 8 | 2026-12-31 |
