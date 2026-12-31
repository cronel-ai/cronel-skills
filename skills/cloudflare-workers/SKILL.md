---
name: cloudflare-workers
description: Builds and changes Cloudflare Workers with the tool the project already uses, and avoids the mistakes that only show under real traffic. Use it when a project has a wrangler file or a cloudflare.config.ts, when you write Worker code, choose between KV, D1, R2 and Durable Objects, or set a secret there.
license: MIT
metadata:
  version: "1.0"
---

# Cloudflare Workers

A Worker is not a small Node server: many requests share one memory, and work ends with the answer.

1. **The project's file decides the tool.** There are two:

   | File in the project | Tool |
   |---|---|
   | `wrangler.jsonc`, `wrangler.json`, `wrangler.toml` | `wrangler` |
   | `cloudflare.config.ts` | `cf` |

   Use the version the project has installed. Do not run `cf dev`, `cf build` or `cf deploy` in a Wrangler project; moving over is a task of its own. With both files, follow the scripts in `package.json`. With neither, ask; `cf` would set the project up by itself and change files. Before you use `cf` or move a project, read `references/the-cf-tool.md`.
2. **Know whether a command hits real data.** Many Wrangler data commands work on a local copy unless you add `--remote`; `cf` works on the real data unless you add `--local`. Write the flag out every time. Before you change real data or deploy, show the person the account, the environment and the command, and wait for a yes.
3. **Keep nothing about a request in a global variable.** The next visitor may get it.
   ```ts
   // wrong
   let user: User;
   export default { async fetch(req, env) { user = await login(req, env); return page(); } };
   // right
   export default { async fetch(req, env) { const user = await login(req, env); return page(user); } };
   ```
4. **Wait for every promise.** Work nobody waits for is cancelled with the answer. Use `await`, or `ctx.waitUntil(promise)` for what may finish later. It gets about 30 seconds; longer work belongs in a queue.
5. **Choose the store by what must be true:**

   | Need | Store |
   |---|---|
   | Read often, may be a minute old | KV |
   | Relations and queries | D1 |
   | Files | R2 |
   | Counting, locks, one order for all | Durable Objects |

   A counter or a balance in KV loses updates.
6. **Secrets do not go into the configuration file.** `wrangler secret put` deploys at once. The person types the value.
7. **Repeat bindings per environment.** In Wrangler, bindings and variables are not passed on to `env.<name>`. A preview with the same database ID writes to the production database.
8. Before you load big files into memory, call many addresses in one request, or roll back, read `references/limits-and-rollback.md`.

**Stop and ask** before a deploy to production, a migration on real data, deleting a store or a Durable Object class, and before moving to the other tool.

Done when it ran locally, two requests at once did not mix, the deploy went to the agreed account, and the real address answers.
