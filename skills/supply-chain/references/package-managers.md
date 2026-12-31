# Package managers: what is on, what is off

State of December 2026. Check the installed version (`npm --version` and so on) and its own documentation before you rely on a line here. An older version may ignore a setting it does not know.

## Install scripts and waiting time

| Manager | Scripts of dependencies | Minimum age of a version |
|---|---|---|
| npm 12 | Blocked unless listed in `allowScripts` in `package.json`; skipped with a list at the end | `min-release-age`, in **days**, off |
| npm 11 and older | Run. Set `ignore-scripts=true` in `.npmrc` | `min-release-age` in late 11 versions; see `npm config ls -l` |
| pnpm 12 | Blocked unless listed in `allowBuilds`; the install fails | `minimumReleaseAge`, in **minutes**, 1440 |
| Yarn 4 | `enableScripts` is off; allow one with `dependenciesMeta.<name>.built` | `npmMinimalAgeGate`, `1d` |
| Yarn 1 | Run | Not available |
| Bun | Blocked unless in `trustedDependencies` | `minimumReleaseAge`, in **seconds** or with a unit, off |
| pip | Building from source runs code. `--only-binary :all:` refuses source packages | `--uploaded-prior-to P3D`, off |
| uv | The same; `--no-build` refuses it | `exclude-newer = "7 days"`, off |
| Cargo | `build.rs` and macros always run at build time | `registry.global-min-publish-age = "7 days"`, from 1.100, off |
| Bundler | Native extensions run code on install | `bundle config set cooldown 7`, off |
| Composer | Scripts of dependencies do not run; plugins do, if `allow-plugins` names them | See its documentation |
| Go | Fetching and building runs no package code | See its documentation |

## Traps

- **npm:** approve with `npm install-scripts approve <name>`. It writes the exact version, so the next version asks again. `npm install-scripts ls` shows what is waiting. To make a skipped script an error, set `strict-allow-scripts=true`; it is off by default. Git and web addresses as dependencies are refused unless `allow-git` and `allow-remote` say otherwise.
- **npm and security fixes:** when the fix is younger than the minimum age, `npm audit fix` keeps the vulnerable version and ends with an error. Exempt that package with `min-release-age-exclude`, and take the line out when the fix is old enough.
- **pnpm:** the built-in day is soft. When no version is old enough, pnpm takes a newer one. It becomes strict when you set the value yourself. `trustPolicy: no-downgrade` refuses a version that was published with weaker proof than earlier ones; it is off.
- **uv:** `exclude-newer` works only for registries that give an upload time.
- **Update bots:** Dependabot waits three days by default for version updates and not at all for security updates. Renovate has its own `minimumReleaseAge`.

## Only what the lock file says

| Manager | In CI |
|---|---|
| npm | `npm ci` |
| pnpm | `pnpm install --frozen-lockfile` (default in CI) |
| Yarn 4 | `yarn install --immutable` (default in CI) |
| Bun | `bun ci`; not switched on by CI alone |
| pip | `pip install --require-hashes -r requirements.txt` |
| uv | `uv sync --locked` |
| Cargo | `cargo build --locked` |
| Composer | `composer install`, never `update` |
| NuGet | `dotnet restore --locked-mode` |

## Private packages

- npm, pnpm, Yarn, Bun: use a scope of your own and bind it, `@example:registry=https://npm.example.com/`. Own the same scope on the public registry too.
- pip: one index that serves both, instead of `--extra-index-url`.
- uv: takes a package only from the first index that has it. Leave that strategy as it is.
- NuGet: package source mapping.

## Read the lock file's diff

Look for a source address that is not your registry, a changed checksum for the same version, a package nobody asked for, and a package that suddenly has an install script. The file is long, and that is why things hide there.
