| Claim | Source | Version | Checked |
|---|---|---|---|
| Newest versions and the Node versions they need | https://registry.npmjs.org/express, https://registry.npmjs.org/fastify, https://registry.npmjs.org/@nestjs/core, https://registry.npmjs.org/hono | 5.3.0, 5.12.10, 12.8.0, 5.0.7 | 2026-12-31 |
| An unhandled rejection ends the process since Node 15 | https://nodejs.org/api/cli.html#--unhandled-rejectionsmode | 26 | 2026-12-31 |
| `keepAliveTimeout` of 5 seconds plus a buffer of 1 second since 24.6 and 22.19 | https://nodejs.org/api/http.html | 26 | 2026-12-31 |
| Express 4 to 5: all changes named | https://expressjs.com/en/guide/migrating-5.html | 5.3 | 2026-12-31 |
| Express: promises, `next(err)`, four parameters | https://expressjs.com/en/guide/error-handling.html | 5.3 | 2026-12-31 |
| Express: `trust proxy` | https://expressjs.com/en/guide/behind-proxies.html | 5.3 | 2026-12-31 |
| Body limit of 100 kB; `raw` | https://github.com/expressjs/body-parser | 2 | 2026-12-31 |
| Fastify 4 to 5: all changes named | https://fastify.dev/docs/v5.12.x/Guides/Migration-Guide-V5/ | 5.12 | 2026-12-31 |
| Fastify: limits, `trustProxy`, `listen` on `localhost` | https://fastify.dev/docs/v5.12.x/Reference/Server/ | 5.12 | 2026-12-31 |
| Fastify: a hop count trusts nobody since 5.12.1 | https://github.com/fastify/fastify/blob/v5.12.1/lib/request.js, compared with v5.12.0 | 5.12.1 | 2026-12-31 |
| Fastify: return in async handlers | https://fastify.dev/docs/v5.12.x/Reference/Routes/ | 5.12 | 2026-12-31 |
| Fastify: plugins, hooks and parsers count only in their scope | https://fastify.dev/docs/v5.12.x/Reference/Encapsulation/, https://fastify.dev/docs/v5.12.x/Reference/ContentTypeParser/ | 5.12 | 2026-12-31 |
| Fastify: the schema changes the input | https://fastify.dev/docs/v5.12.x/Reference/Validation-and-Serialization/ | 5.12 | 2026-12-31 |
| Fastify: fields missing in a response schema are left out | https://github.com/fastify/fast-json-stringify | main | 2026-12-31 |
| NestJS 11 to 12 | https://docs.nestjs.com/migration-guide | 12 | 2026-12-31 |
| NestJS: what the pipes check | https://docs.nestjs.com/techniques/validation | 12 | 2026-12-31 |
| Nested objects need `@ValidateNested()` | https://github.com/typestack/class-validator | main | 2026-12-31 |
| NestJS: guards, filters, order, scopes | https://docs.nestjs.com/guards, https://docs.nestjs.com/exception-filters, https://docs.nestjs.com/faq/request-lifecycle, https://docs.nestjs.com/fundamentals/provider-scopes | 12 | 2026-12-31 |
| NestJS: hybrid apps | https://docs.nestjs.com/faq/hybrid-application | 12 | 2026-12-31 |
| NestJS: shutdown, open connections, raw body and body limit | https://docs.nestjs.com/fundamentals/lifecycle-events, https://docs.nestjs.com/faq/keep-alive-connections, https://docs.nestjs.com/faq/raw-body | 12 | 2026-12-31 |
| Hono 4 to 5 | https://hono.dev/docs/guides/migrating-to-v5 | 5.0 | 2026-12-31 |
| Hono: order, validators, body limit, raw body, Node | https://hono.dev/docs/api/routing, https://hono.dev/docs/guides/validation, https://hono.dev/docs/middleware/builtin/body-limit, https://hono.dev/docs/api/request, https://hono.dev/docs/getting-started/nodejs | 5.0 | 2026-12-31 |
| Hono: `timeout()` is a race and does not stop the handler | https://github.com/honojs/hono/blob/main/src/middleware/timeout/index.ts | main | 2026-12-31 |

That a proxy with a longer idle time causes rare 502 answers is our conclusion from the time limit in the Node docs, not a sentence from them. The Node docs do say that the buffer is there to reduce connection resets.

That a cookie signed by Hono 4 logs users out follows from the guide's statement that it fails verification. Whether your app notices depends on what the cookie holds.
