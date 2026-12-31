# Compiler versions and settings

Checked with TypeScript 7.1 (December 2026). Look at the installed version first: `node_modules/typescript/package.json`.

## What changed

TypeScript 7 is a rewrite in Go, about ten times faster, with the type rules of 6. Version 6 warned about old options, version 7 refuses them.

| Setting | Since 6.0 | What you notice |
|---|---|---|
| `types` | Default is `[]`; before, every `@types` package was loaded | `process`, `describe` or `Buffer` is suddenly unknown. Write `"types": ["node", "vitest/globals"]` |
| `rootDir` | Default is the folder of the tsconfig | Output lands in `dist/src/…`. Write `"rootDir": "./src"` |
| `strict` | On by default | Many new errors in a project that never set it |
| `module`, `target` | `esnext`, and the newest yearly standard | Set both when an old browser or runtime matters |
| `tsc file.ts` next to a tsconfig | An error (TS5112); before, it silently ignored the tsconfig | Check the project, not one file |

Removed in 7.0: `baseUrl`, `moduleResolution` `node`/`node10`/`classic`, `target: es5`, `downlevelIteration`, `module` `amd`/`umd`/`system`, `esModuleInterop: false`. Write `paths` relative to the tsconfig. In 6.0 `"ignoreDeprecations": "6.0"` delays this; in 7.0 it does not help.

## Before you raise the version to 7

Tools that call the compiler from code break first. 7.0 had no such interface and the one in 7.1 is new and different. typescript-eslint 8 still needs version 6 or older under the name `typescript`. Its peer range (`<6.1.0`) shows this at install time; do not force past it. Both can live side by side:

```json
{
  "devDependencies": {
    "@typescript/native": "npm:typescript@^7.1.0",
    "typescript": "npm:@typescript/typescript6@^6.0.2"
  }
}
```

`tsc` is then version 7, `tsc6` is version 6, and the linter finds the old interface.

These also need 6 under the name `typescript`: Angular 22 (`>=6.0 <6.1`), ts-jest 29, typedoc 0.28, `@astrojs/check` 0.9 and vue-tsc 3. The last one does not say so in its peer range; it opens a file that 7 no longer ships. svelte-check 4.8 takes 7.1 as an experiment, not 7.0. Check every other framework, code generator and the editor in the same way. Go through 6.0 with no `ignoreDeprecations` left, then to 7.

## Which `module`

| The code is run by | Setting |
|---|---|
| A bundler (Vite, Next.js, esbuild) | `"module": "preserve"`, `"noEmit": true`; it implies `moduleResolution: bundler` |
| Node, or a published library | `"module": "nodenext"`; relative imports need the extension |

Do not switch an import error off by changing `module`. A library that builds only with `bundler` can fail for people who run it in Node.

## Worth adding to `strict`

`strict` does not include these:

- `noUncheckedIndexedAccess`: `list[0]` becomes `T | undefined`, which it is.
- `exactOptionalPropertyTypes`: `{ name?: string }` no longer accepts `name: undefined`. This matters for updates, where "missing" and "empty it" differ.
- `verbatimModuleSyntax`: an import that is only a type has to say `import type`.

In an old project each one brings many errors. Turn one on, in its own change, and ask first.

## Running `.ts` directly in Node

Node 22.18, 24 and later remove the types and run the file. Then:

- `enum`, `namespace` with code, and `constructor(private x: T)` fail. `"erasableSyntaxOnly": true` reports them early.
- Imports need the real extension: `./user.ts`. Allow it with `allowImportingTsExtensions`, or `rewriteRelativeImportExtensions` when you also build.
- The tsconfig is ignored, `paths` included. Use `imports` in package.json, with names that start with `#`.
- `.tsx` files, and `.ts` files inside `node_modules`, are refused.
