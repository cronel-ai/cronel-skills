# Build, metadata and other surprises

## The build or production differs from `next dev`

| You see | Cause | Do |
|---|---|---|
| Build fails: a `webpack` config was found | Turbopack is the default since 16; a plugin may have added the config | Move the setting to `turbopack`, or `next build --webpack` for now. Version 17 drops webpack |
| Build fails: missing `default.js` | Every parallel route slot needs one since 16 | Add one that returns `null` or calls `notFound()` |
| `Can't resolve 'fs'` | A client file imports a server module, maybe through an `index.ts` that exports everything | Import from the exact file; add `server-only` to the module |
| Build fails: `useSearchParams` without Suspense | A static page reads the address in a client component | Put that component in `<Suspense>` |
| Prerender error without a useful line | Production output is shortened | `next build --debug-prerender`, on your machine only |
| "An error occurred in the Server Components render" and a digest | The message is hidden from the browser on purpose | Search the server log for the digest |
| "Failed to find Server Action" after a deploy | The open page belongs to the previous build | Ask for a reload; with several servers set `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` to the same value |
| Server function refuses a file | Limit of 1 MB for the body | `serverActions.bodySizeLimit` (under `experimental` in 16.5), or upload straight to storage |
| `quality={90}` has no effect | Only 75 is allowed by default since 16 | Add it to `images.qualities` |
| Lint errors after the upgrade | `next lint` is gone and the hooks rules are stricter | Run the linter itself; fix the findings |

`next build` 16 no longer prints JavaScript sizes. Use `next build --analyze` (16.5).

## Files that behave in ways you may not expect

- `error.tsx` does not catch an error in the `layout.tsx` beside it; the one above does. For the root there is `global-error.tsx`, with its own `<html>` and `<body>`. From 16.3 it receives `retry()`, which loads again; `reset()` only renders again.
- `loading.tsx` does not cover the layout beside it. A slow `await` in a layout holds back everything under it.
- Once streaming has begun the status is 200 for good. A `notFound()` after that shows the page, but the answer is not a 404. With `cacheComponents`, every check at request time comes after that point. Next.js adds `noindex`; a monitor that looks at the status will not notice.
- Cookies can be set only in a server function or a route handler, not while a page renders.
- Server functions run one after the other for each person. Do not load data with them, and do not expect `Promise.all` to help.
- A `proxy.ts` without a `matcher` also runs for images, styles and scripts.
- Components in one page that `await` one after the other add up. Start independent requests together with `Promise.all`, or give each its own `<Suspense>`.
- Do not call your own `route.ts` from a server component. Call the function behind it.

## Metadata

- **Objects are replaced, not merged.** A page that sets `openGraph: { title }` loses the image and description that the layout had set. Share a base object and spread it.
- **What a page does not set, it inherits.** With `alternates: { canonical: '/' }` in the root layout, every page without its own names the home page as its original. Set `canonical` in each page, not in the layout.
- Set `metadataBase` in the root layout, or relative share images point to the wrong host.
- `generateMetadata` and the page often need the same row. `fetch` is shared within one render; wrap a database call in React's `cache()`.
- For a page rendered on request, metadata may arrive after the first content; known crawlers get it in the head. Check with the crawler's name: `curl -A Twitterbot …`.
- `params` in `opengraph-image.tsx` and `id` in `sitemap.ts` are promises since 16.

## Moving up a version

Use the codemod of the target version, one major version at a time, then read what it left as a comment. `middleware.ts` becomes `proxy.ts`, and the function is renamed as well. `proxy` runs in Node only; keep `middleware.ts` if it has to run at the edge.
