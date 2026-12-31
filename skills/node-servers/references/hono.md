# Hono

Newest: 5.0, out since 8 December 2026. Most examples on the web are for version 4.

## True for 4 and 5

- **Order decides.** Handlers and middleware run in the order in which they were registered. A login check that comes after a route does not protect it.
- **A validator needs the right header.** Without `Content-Type: application/json`, the JSON validator gets `{}`. In tests with `app.request()`, set the header, or you test an empty body.
- **There is no body limit** until you add `bodyLimit({ maxSize })` from `hono/body-limit`. On Bun, the server has a limit of its own.
- **`timeout()` answers the client, it does not stop your work.** The handler runs on in the background. Give the slow call its own limit.
- **Raw body for webhooks:** check the signature on `await c.req.arrayBuffer()`, then parse those same bytes.
- **On Node**, `serve()` gives you the server. Closing it on `SIGTERM` is your job, and so are its time limits:

  ```ts
  const server = serve({ fetch: app.fetch, port: 3000 });
  process.on("SIGTERM", () => server.close(() => process.exit(0)));
  ```

- The same code may run on Workers, Bun and Node. Before you use a Node module, look where this project is deployed.

## From 4 to 5

**Silent:**

- **Signed cookies of version 4 no longer verify.** The name is now part of the signature. They look as if they were missing, so users are logged out at the deploy. Plan it, or accept the old cookie for a while with your own check.
- A thrown value that is not an `Error` now goes to `onError`; the original is in `err.cause`.
- A `*` at the end of a segment, as in `/x*/y`, now works the same in every router. Test routes that have one.

**Loud, mostly at build time:**

| Before | Now |
|---|---|
| CommonJS build | ES modules only; Node 22.12 or later |
| `moduleResolution: "node"` | `bundler`, `node16` or `nodenext`. If you compile to CommonJS: `"module": "nodenext"` |
| `hono/bun`, `hono/vercel`, `hono/aws-lambda` and the other adapters | A package each: `@hono/bun`, `@hono/vercel`, `@hono/aws-lambda` |
| `hono/cloudflare-pages` | Removed; use Workers |
| `await c.req.json()` is `any` | It is `unknown`. Use a validator, not a cast |
| `c.req.query()` gives strings | Each value may be `undefined` |
| `c.json(undefined)` gives an empty answer | It throws. For no content use `c.body(null, 204)` |
| `app.mount()`, `app.fire()`, `c.req.routePath` | `mount()` from `hono/mount`, `fire()` from `@hono/service-worker`, `routePath(c)` from `hono/route` |

Raise `hono`, `@hono/node-server` and the validator packages together, then run the type check first. It finds most of the second list and none of the first.
