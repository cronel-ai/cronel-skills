Current on 2026-12-31: Wrangler 4.177.0, `cf` 1.4.0. "The project's file decides" is our rule; it follows from what each tool reads.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Two tools, what each reads, keep Wrangler until the project is moved | https://developers.cloudflare.com/cf/wrangler/ | cf 1.4 | 2026-12-31 |
| Automatic setup with neither file, also in CI and with `--dry-run`; Wrangler projects stop in CI | https://developers.cloudflare.com/cf/projects/, https://developers.cloudflare.com/cf/ci/ | cf 1.4 | 2026-12-31 |
| `cloudflare.config.ts`, `"type": "module"`, no Bun | https://developers.cloudflare.com/cf/projects/cloudflare-config/ | cf 1.4 | 2026-12-31 |
| Sign-in, environment variables, `cf cli search`, `cf schema` | https://developers.cloudflare.com/cf/get-started/ | cf 1.4 | 2026-12-31 |
| Missing stores are created unless `--no-provision` | https://developers.cloudflare.com/cf/projects/ | cf 1.4 | 2026-12-31 |
| Local or remote by default | https://developers.cloudflare.com/workers/wrangler/commands/d1/, https://developers.cloudflare.com/workers/wrangler/commands/kv/ | 4.177 | 2026-12-31 |
| Bindings and variables are not inherited per environment | https://developers.cloudflare.com/workers/wrangler/environments/ | 4.177 | 2026-12-31 |
| Global state, waiting for promises | https://developers.cloudflare.com/workers/best-practices/ | current | 2026-12-31 |
| `ctx.waitUntil()` and its 30 seconds | https://developers.cloudflare.com/workers/runtime-apis/context/ | current | 2026-12-31 |
| Memory, computing time, calls, body size, error 1102 | https://developers.cloudflare.com/workers/platform/limits/ | current | 2026-12-31 |
| KV can take 60 seconds or longer and has no atomic operations | https://developers.cloudflare.com/kv/concepts/how-kv-works/ | current | 2026-12-31 |
| D1 limits | https://developers.cloudflare.com/d1/platform/limits/ | current | 2026-12-31 |
| Time Travel overwrites the database | https://developers.cloudflare.com/d1/reference/time-travel/ | current | 2026-12-31 |
| Signed addresses for R2 | https://developers.cloudflare.com/r2/api/s3/presigned-urls/ | current | 2026-12-31 |
| Secrets: deployed at once, `versions secret put`, `.dev.vars` before `.env` | https://developers.cloudflare.com/workers/configuration/secrets/ | 4.177 | 2026-12-31 |
| Previews share stores with the same ID | https://developers.cloudflare.com/workers/previews/ | current | 2026-12-31 |
| What a rollback does not bring back | https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/ | current | 2026-12-31 |
| Spending limit | https://developers.cloudflare.com/workers/platform/spend-management/ | current | 2026-12-31 |
