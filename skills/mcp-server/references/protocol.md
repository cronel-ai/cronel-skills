# The protocol, version 2026-07-28

Checked on 2026-12-31. Look at modelcontextprotocol.io/specification for a newer version, and at your SDK's notes for what it supports. SDKs take up new versions at their own pace.

## What changed against 2025-11-25

| Before | Now |
|---|---|
| `initialize`, then a session with `Mcp-Session-Id` | No handshake, no session. Each request carries its version and the client's abilities in `_meta`. |
| | A server has to answer `server/discover`. |
| The server sends a request to the client in the middle of a call | The tool returns `resultType: "input_required"` with its questions. The client calls again with the answers. |
| An open GET stream, resumed after a break | Gone. One POST endpoint. A client that closes the response cancels the call. |
| Tasks in the core | An extension. |
| Lists without a lifetime | Lists carry `ttlMs` and `cacheScope`. |

Deprecated: roots, sampling, protocol logging and dynamic client registration, which can be removed from July 2027 on, and the old HTTP+SSE transport, which any next version may remove. Do not build new things on them.

Old clients still exist. An SDK that serves both kinds is easier than writing it yourself. An unsupported version gets error `-32022` with the list of supported ones.

## The SDKs

| | New | Old |
|---|---|---|
| TypeScript | `@modelcontextprotocol/server`, `@modelcontextprotocol/client` (2.x) | `@modelcontextprotocol/sdk` is 1.x and gets only fixes, promised until at least January 2027 |
| Python | `mcp` 2.x: `from mcp.server import MCPServer` | `from mcp.server.fastmcp import FastMCP` fails in 2.x |

Most examples show the old names. In an existing project stay with its major version, unless the task is the upgrade. Then follow the migration guide in the SDK's repository.

## State between calls

- Return a handle, such as `basket_id`, and take it as an argument. Make it impossible to guess, let it expire, and check on every call that it belongs to this user. Holding a handle is no proof of identity.
- If it has expired, say so in the error, so the model makes a new one.
- `requestState` goes through the client and can be changed there. Sign it and check it.
- The list of tools may depend on the user's rights. It must not depend on earlier calls. Keep its order fixed, or the client's prompt cache is lost.

## Tools

- Names: 1 to 128 characters, letters, digits, `_`, `-` and `.`.
- No parameters: `{"type": "object", "additionalProperties": false}`.
- With an `outputSchema`, `structuredContent` has to match it. Send the same as text too, for clients that show only text.
- A failed check of the input is a tool result with `isError: true`, so that the model can correct itself.

## Transports

**stdio**, for a server on the person's machine: one message per line on stdout. A stray `print` breaks the connection. Credentials come from the environment, not from tool arguments.

**Streamable HTTP**, for everything remote:
- Check the `Origin` header and answer 403 when it is wrong. Otherwise a web page in the person's browser can reach a local server.
- Bind a local server to `127.0.0.1`, not `0.0.0.0`.
- Behind a proxy, turn off buffering for streamed answers (`X-Accel-Buffering: no`).
- Set a time limit and a request limit per user.

## Authorization over HTTP

- Your server is an OAuth 2.1 resource server. Use an existing authorization server.
- Publish Protected Resource Metadata. Answer 401 with a `WWW-Authenticate` header that points to it and names the scope.
- Accept only tokens issued for *your* server: check the audience, issuer, expiry and scope.
- Do not pass the client's token on to another API. Get a separate one for that. Otherwise the other API cannot tell who is calling, and its limits no longer hold.
- Start with a small read scope. Ask for more when a tool needs it.

## Trying it

The official MCP Inspector lists and calls your tools, with a command line mode for CI. It is an npm package that `npx` downloads, so ask before the first use. Test these too: a call without a token, with another user's id, with an expired handle, and twice in a row with the same key.
