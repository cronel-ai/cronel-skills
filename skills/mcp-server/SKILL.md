---
name: mcp-server
description: Builds or reviews an MCP server with few clear tools, checked input, errors a model can act on and safe access. Use it when you connect a product, a database or an API to agents over the Model Context Protocol, or when agents call the wrong tool or drown in long results.
license: MIT
metadata:
  version: "1.1"
---

# MCP server

The reader of your interface is a model. It sees names, descriptions and error texts only. The protocol itself changed a lot in 2026, so code from memory is probably old.

1. **Settle the version first.** The current specification is 2026-07-28. It removed the `initialize` handshake and the session, and the SDKs renamed packages and classes. Look up what the project's SDK and clients support. Read `references/protocol.md` before you write code or install a package.
2. **Start from what people want done, not from your API.** One `create_invoice` that looks up the customer beats three tools that mirror endpoints. Leave out what nobody asked for: a model picks worse from a long list.
3. **Write each tool for someone who cannot ask back:** what it does, when *not* to use it, what comes back, and the limits. Give parameters clear names (`customer_id`, not `id`), enums, formats and one example. Do not ask for what the server already knows, such as the signed-in user.
4. **Check every input on the server.** The schema is a hint to the model, not a guard. Check rights for the signed-in user on every call and for each object, not only when the list of tools is made.
5. **Return errors the model can use,** as a normal result with `isError: true`:
   ```
   Bad:  Error 422
   Good: due_date is in the past (2025-01-03). Today is 2026-12-31. Send a later date.
   ```
   Protocol errors are for an unknown tool or a broken request. Keep stack traces, keys and other people's data out of both.
6. **Keep results short.** Return names next to ids, the fields that matter, and a limit with a way to get the next page. If you cut something, say how much is left and how to narrow the search.
7. **Mark effects honestly.** Set `readOnlyHint`, `destructiveHint` and `idempotentHint`; without them a tool counts as one that may destroy. These hints protect nothing. For a write, take an idempotency key, since a lost answer leads to a second call.
8. **Treat text you pass on as untrusted.** A ticket or a web page may hold instructions. Return it as data, marked with its origin. See the `prompt-injection` skill.
9. **Test with a model.** Give an agent real tasks through the server and read the calls: wrong tool, invalid arguments, the same call repeated. Fix names and descriptions first.

On stdio, print nothing but protocol messages to stdout; logs go to stderr.

Done when an agent solves the real tasks, a user without rights gets a refusal, and each error text says what to do next.
