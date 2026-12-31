# Limits and going back

Checked on 31 December 2026. Limits change and depend on the plan. Look at the limits page in Cloudflare's documentation before you build on a number.

## Limits that decide how you build

| Limit | Free | Paid |
|---|---|---|
| Memory, shared by all requests in one instance | 128 MB | 128 MB |
| Computing time per request | 10 ms | 30 s, up to 5 min with `limits.cpu_ms` |
| Calls to other addresses and stores per request | 50 | 10,000 |
| Calls waiting for the start of an answer at the same time | 6 | 6 |
| Size of a request body (depends on the domain's plan) | 100 MB | 100 MB on Pro, 200 MB on Business |

Waiting does not count as computing time. Error 1102 means that computing time or memory ran out.

What follows from this:

- **Pass big bodies through, do not collect them.**
  ```ts
  // wrong: the whole file in shared memory
  const data = await (await fetch(url)).arrayBuffer();
  return new Response(data);
  // right
  const res = await fetch(url);
  return new Response(res.body, res);
  ```
- **Large uploads go straight to R2** with a signed address, not through the Worker.
- **More than six calls at once wait in line.** A call counts until the first bytes of its answer arrive, so slow addresses block the others.
- **Do not keep a connection or a stream in a global variable.** Using it from another request fails with "Cannot perform I/O on behalf of a different request".

## Stores

- **KV:** a change can take 60 seconds or longer to be seen everywhere. There is no "add one".
- **D1:** at most 100 values per query, so split long lists. 10 GB per database on the paid plan, 500 MB on the free one. Always pass values with `.bind()`.
- **D1 has a way back:** Time Travel restores to a minute within the last 30 days (free: 7). It overwrites the database as it is now. Show the person the point in time and wait for a yes.
- **Migrations:** `wrangler d1 migrations list DB --remote` shows what is still open. Apply locally first.

## Previews

Previews use the same KV, D1 and R2 as production when the ID is the same. Give them their own. Durable Objects are separate. A service binding calls the deployed Worker, not the one in the preview.

## Going back

`wrangler rollback` brings back the code and its settings. It does not bring back:

- data in KV, D1, R2 or Durable Objects,
- the state before a migration of a Durable Object class; past that point no rollback is possible.

So the old code has to be able to live with the new data. Change the database in two steps: add first, remove one release later.

Pages that are still open ask for the files of the version they came from. Keep old file names available for a while, or let the page reload when a file is missing.

## Watch the money

The spending limit for Workers holds for the whole account. When it is reached, production stops too. It covers requests and computing time, not KV, R2 or Durable Objects.
