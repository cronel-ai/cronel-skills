# Express and Fastify

## Express

Newest: 5.3 (Node 18 or later). Version 4 is still common; look before you write.

**Errors.** In 5, a rejected promise from a handler goes to the error handler by itself. In 4 it does not: the request hangs. There, wrap the handler or call `next(err)`. In both, a promise chain has to be returned, and an error in a callback needs `next(err)`. The error handler has four parameters and comes last.

**Silent changes from 4 to 5:**

| What | In 5 |
|---|---|
| `req.body` without a parser | `undefined`, no longer `{}` |
| `?a[b]=1` in the query | Stays the plain key `a[b]`. For the old way: `app.set("query parser", "extended")` |
| `express.urlencoded()` | `extended` is `false`. Set it if forms send nested fields |
| `express.static` | Files under `.well-known` give 404, so certificates and app links break. Serve that folder with `dotfiles: "allow"` |
| `/*splat` | Gives a list, `["a", "b"]`. A parameter that did not match is missing |
| `app.listen(port, cb)` | The callback also gets the error, for example when the port is taken. Look at its first argument, or the app says "started" and is not |

Loud changes: `*` needs a name (`/*splat`, or `/{*splat}` to include `/`), `/:file.:ext?` becomes `/:file{.:ext}`, and `res.json(obj, 201)` becomes `res.status(201).json(obj)`. The guide has codemods for many of them; read their diff.

**Body:** 100 kB by default. **Webhook:** put `express.raw({ type: "application/json" })` on that route, and register it before `express.json()`.

**Proxy:** `app.set("trust proxy", 1)` for exactly one proxy, or its addresses. `true` takes the leftmost address, which the client can write.

## Fastify

Newest: 5.12 (Node 20 or later). Version 6 is a release candidate; do not write for it.

**Handlers.** In an `async` handler return the value. If you use `reply.send()`, write `return reply.send(...)`. Do not mix `async` with `done` in hooks or plugins.

**Plugins have walls.** A hook, decorator, error handler or parser registered inside a plugin works only there and below. That is why a login hook in `auth.js` can protect nothing. Wrap it in `fastify-plugin` when it should reach the parent, and test one route without login.

**Schemas change the input.** By default Fastify turns `"5"` into `5`, fills in defaults and removes fields when `additionalProperties` is `false`. An unknown field is therefore dropped, not refused. A `response` schema also drops every field that it does not name.

**Silent changes:**

- Since 5.12.1, `trustProxy: 1` trusts nobody. No error is raised, but `request.ip` becomes the proxy's address and one rate limit counts all users together. Give the proxy's address or range.
- From 4 to 5: `req.hostname` has no port any more, use `req.host`.
- From 4 to 5: a `DELETE` with a JSON content type and an empty body is refused.
- From 4 to 5: `date-time` in a schema needs a time zone.

Loud: schemas must be complete (`type: "object"` with `properties`), a logger of your own goes into `loggerInstance`, `reply.redirect(url, 302)` has the address first.

**Limits:** body 1 MiB. Idle connections stay 72 seconds, not 5. `requestTimeout` is off, so set it when no proxy stands in front.

**Webhook:** register the parser inside the plugin that holds only this route:

```js
fastify.register(async (scope) => {
  scope.addContentTypeParser("application/json", { parseAs: "buffer" },
    (req, body, done) => done(null, body));   // request.body is now the raw buffer
  scope.post("/webhooks/shop", handler);
});
```

**In a container** listen on `0.0.0.0`; the default is `localhost` only.
