---
name: nextjs-app
description: Builds and fixes Next.js App Router pages with the caching model, server and client border, server functions and metadata of the installed version. Use it when you add or change a route, layout or server function in a Next.js app, see stale or missing data, or a page works in next dev and fails in next build.
license: MIT
metadata:
  version: "1.0"
---

# Next.js App Router

What is cached, when code runs and who may call it changed in versions 14, 15 and 16. What you remember is probably from another version.

1. **Look first:** the `next` version in `node_modules`, and `cacheComponents` in the config. From 16.2 the matching documentation is on disk: search `node_modules/next/dist/docs/` and trust it over memory. Before 16.5.2 and 15.5.31 there are published security holes; say so if you find an older version.
2. **Find out which caching model the app uses.** `cacheComponents: true` is the new one, and the default in new apps since 16.4. The two do not mix: `export const revalidate` or `dynamic` is an error in the new one. Read `references/caching.md` before you cache, refresh or debug stale data.
3. **Request data is a promise:** `await params`, `await searchParams`, `await cookies()`, `await headers()`. From 16 the old synchronous form is gone. Read them in the smallest component, inside `<Suspense>`, so that the rest of the page does not wait.
4. **Every `'use server'` function is a public address.** Anyone can call it with any arguments. A check in the page, the layout or `proxy.ts` does not protect it:
   ```ts
   "use server";
   export async function deletePost(input: unknown) {
     const user = await requireUser();         // who is it
     const id = PostId.parse(input);           // is the input valid
     await deletePostOwnedBy(id, user.id);     // may they do this to this row
     updateTag("posts");
   }
   ```
   Return expected errors as values, and never a whole database row.
5. **Check rights next to the data,** in one server-only module. `proxy.ts` (called `middleware.ts` before 16) is fine for redirects and headers; the makers state that it is not a security border. A layout does not run again when people move between its pages.
6. **Keep secrets on the server.** Put `import "server-only"` in files that touch the database or keys. Pass client components only the fields they show. `NEXT_PUBLIC_` values are written into the browser code at build time, so one image cannot serve two environments with them.
7. **Call `redirect()` and `notFound()` outside `try`.** They work by throwing, and your `catch` would eat them.

Before you change metadata, images, environment values or the build, read `references/build-and-metadata.md`.

Check it with `next build` and `next start`. `next dev` renders more often, skips prefetching and hides errors that stop a build. In 16 the build no longer runs the linter.

Done when the production build passes, the build output shows each changed route as static or dynamic as you meant, and a server function called without a session refuses.
