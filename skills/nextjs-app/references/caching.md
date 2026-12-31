# Caching in Next.js 16

First look for `cacheComponents` in `next.config`. Version 17 will make the new model the default.

## New model: `cacheComponents: true`

Nothing is cached unless you say so. The page has a fixed shell that is built ahead, and holes that are filled per request.

| Data | What to write |
|---|---|
| Same for everybody, may be a little old | `"use cache"`, `cacheLife("hours")`, `cacheTag("posts")` in the function |
| Fresh each time, or for one person | No directive; put the component in `<Suspense>` |
| Cached and shared between servers | `"use cache: remote"` |

```ts
export async function getPosts(category: string) {
  "use cache";
  cacheLife("hours");
  cacheTag("posts");
  return db.posts.byCategory(category);
}
```

Traps:

- **Arguments and captured values are the key.** Pass `userId` in and the entry belongs to that user. Read the user some other way inside, and one person may get the data of another.
- **No `cookies()`, `headers()` or `searchParams` inside, not even in a helper it calls.** On a dynamic route this passes the build and fails under `next start`. Read them outside and pass the value.
- **Passing a promise (`params`) into a cached function** makes the build wait and stop after 54 seconds. Await it first.
- **Plain `"use cache"` lives in memory.** On serverless hosting it is often empty again at the next request.
- **`Date.now()`, `new Date()`, `Math.random()`** while building the shell are errors. Cache the value, or `await io()` (from `next/cache`) inside a `<Suspense>`.
- **`export const dynamic`, `revalidate`, `fetchCache`, `runtime`** have to go. `force-dynamic` needs nothing in its place.
- **Pages stay alive, hidden, after you leave them.** Open menus and form text are still there when you return. Effects are cleaned up and start again.
- An insight appears in the dev overlay while the page still answers 200. Look at the overlay or the server log, not only at the response.

## Older model: no `cacheComponents`

- `fetch` is not cached by default since 15. But when nothing on the route reads request data, the page is built once, and the `fetch` with it. That is why data is fresh in `next dev` and frozen in production.
- To be fresh: `fetch(url, { cache: "no-store" })`, or `await connection()` before a database read. A database call does not make a page dynamic.
- To cache: `fetch(url, { next: { revalidate: 3600, tags: ["posts"] } })`, or `unstable_cache` for other sources.
- `GET` in `route.ts` is not cached by default.

## After a change

| You are in | You want | Call |
|---|---|---|
| A server function | The person sees their own change now | `updateTag("posts")` |
| A server function or a route handler | Others may see the old version for a moment | `revalidateTag("posts", "max")` |
| A route handler, such as a webhook | The old version must be gone | `revalidateTag("posts", { expire: 0 })` |
| A server function, the data is not cached | Show the page again | `refresh()` |

- `revalidateTag("posts")` with one argument is out of date and a type error in 16.
- `"max"` serves the old content to the next visitor once more, and does not refresh the open page. People report this as "I saved and nothing changed".
- `updateTag` works only in a server function.
- A misspelled tag does nothing and gives no error. Keep the names in one file.

## See what happened

- The table at the end of `next build`: `○` is static, `ƒ` is rendered on request.
- `NEXT_PRIVATE_DEBUG_CACHE=1 next start` logs hits and misses.
- Several servers do not share the cache by default. Refreshing on one leaves the others old until you set up a shared cache handler.
