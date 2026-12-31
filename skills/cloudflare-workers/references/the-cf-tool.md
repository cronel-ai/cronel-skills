# The `cf` tool and Wrangler

Checked with `cf` 1.4 and Wrangler 4.177. Look at `cf --version` and `wrangler --version` in the project first.

Both are made by Cloudflare. Wrangler has not been switched off. A project that works with Wrangler does not have to move.

## What differs

| | Wrangler | `cf` |
|---|---|---|
| Configuration | `wrangler.jsonc`, `.json`, `.toml` | `cloudflare.config.ts` |
| Environment | `--env staging` | `--mode staging` |
| Data commands | often local unless `--remote` | remote unless `--local`, which only some commands have |
| Names a database by | name or binding | ID |
| Sign-in | `wrangler login` | `cf auth login`, a separate one |

Both read `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`. The person signs in; you do not ask for the token.

`cf` runs on Node.js, not on Bun. The project needs `"type": "module"`.

```ts
// cloudflare.config.ts
import { defineConfig } from "cf/config";

export default defineConfig({
  worker: {
    name: "shop-api",
    compatibilityDate: "2026-12-01",
    entrypoint: "./src/index.ts",
  },
});
```

Do not guess commands. Ask the tool: `cf cli search "create database"`, `cf schema d1 create`.

## What it does by itself

- **In a Wrangler project,** `cf dev`, `cf build` and `cf deploy` ask in a terminal whether to move the project. In CI they stop and change nothing.
- **In a project with neither file,** `cf` sets it up. In CI, or wherever nobody can answer, it installs packages and changes files without asking, even with `cf deploy --dry-run`. Commit first, so that you can see what changed.
- **`cf deploy` creates missing stores** for bindings without an ID. If the ID was only forgotten, you get a new empty database instead of the real one. Use `--no-provision` when everything should exist already.

## Moving a project

Only when the person asked for it.

1. Commit everything. Work on a branch.
2. `cf migrate --dry-run` and read what it would change.
3. `cf migrate`, then compare line by line: name, account, routes, bindings with their IDs, variables, schedules, compatibility date and flags.
4. Do by hand what it leaves out: Durable Object migrations, Workflows, Containers, previews, and the scripts in `package.json` and CI.
5. Deploy to a test environment first.

Wrangler does not read `cloudflare.config.ts`. As long as a script or a colleague still runs Wrangler, both files have to exist and say the same. End that state soon.

## Secrets

- `wrangler secret put NAME` makes a new version and deploys it at once. If you release in steps, use `wrangler versions secret put NAME`.
- With `cf`: `cf workers secrets update NAME --worker shop-api`.
- A plain variable with the name of an existing secret replaces the secret at the next deploy.
- `secrets.required` in the configuration makes a deploy fail when one is missing.
- Locally, Wrangler reads `.dev.vars` or `.env`. When `.dev.vars` exists, `.env` is not read. Keep both out of git.
