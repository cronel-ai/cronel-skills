---
name: node-servers
description: Builds and upgrades Node.js servers with Express, Fastify, NestJS or Hono, so that input is checked while running, no error disappears and a deploy drops no request. Use it when you add routes or middleware to a Node server, when it hangs or loses connections, or when you raise the major version of its framework.
license: MIT
metadata:
  version: "1.0"
---

# Node servers

The four frameworks look alike and differ exactly where it hurts: async errors, body limits and trust in the proxy. Look at what is installed, then write in the style of the routes that are there.

1. **Find the framework, its major version and the Node version** in the lock file and `package.json`. Read the one file that fits before you write:
   - Express or Fastify: `references/express-and-fastify.md`
   - NestJS: `references/nestjs.md`
   - Hono: `references/hono.md`
2. **Check input while the program runs.** `req.body as User` checks nothing; the type is gone after the build. Use the schema tool that the project has, for body, query and path values.
3. **Make sure an async error arrives.** Add one test route or test that throws after an `await`, and look at the answer. A promise that nobody awaits is outside of every handler: since Node 15 its error ends the whole process.
   ```ts
   sendMail(order);                              // wrong: an error here stops the server
   sendMail(order).catch((err) => log.error(err, "mail failed"));
   ```
   Work that may not be lost belongs in a queue.
4. **One error handler for the app.** It logs the cause and gives the caller a neutral text, never `err.message` or the stack.
5. **Do not block the one thread.** `readFileSync`, `pbkdf2Sync` or a loop over a huge array stops all requests.
6. **Set the body limit on purpose.** Defaults differ from 100 kB to none. Raise it for one route, not for all.
7. **A signed webhook needs the raw bytes.** JSON that was parsed and written again has another signature. Each framework has its own way, see its file.
8. **Trust the proxy's address, not everybody.** With "trust all", a client can write its own IP into `X-Forwarded-For` and get past a rate limit.
9. **Line up the time limits.** Node closes an idle connection after 5 seconds by default. If the proxy in front keeps it longer, it can send a request into a closing connection, and you see a rare 502. Set `server.keepAliveTimeout` above the proxy's idle time. Give every call to another service a limit: `fetch(url, { signal: AbortSignal.timeout(5000) })`.
10. **Stop cleanly on `SIGTERM`:** take no new requests, finish the running ones, then close database and queue. Set a timer that ends the process if this hangs, shorter than the time the platform gives you.

Done when a wrong body gives a 4xx, a thrown error gives one logged 500 without details, and a request that runs during `SIGTERM` still gets its answer.
