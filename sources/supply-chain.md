| Claim | Source | Version | Checked |
|---|---|---|---|
| npm: install scripts of dependencies are blocked and listed at the end; `allowScripts`, `npm install-scripts approve`, `ls`; approvals are pinned to the version | https://docs.npmjs.com/cli/v12/commands/npm-install-scripts | npm 12 | 2026-12-31 |
| npm: `strict-allow-scripts` is false; `allow-git` and `allow-remote` are `none`; `min-release-age` in days and off; `min-release-age-exclude`; own your scope on the public registry | https://docs.npmjs.com/cli/v12/using-npm/config | npm 12 | 2026-12-31 |
| npm 11 also has `min-release-age` | https://docs.npmjs.com/cli/v11/using-npm/config | npm 11 | 2026-12-31 |
| `npm audit fix` keeps the vulnerable version when the fix is too young, and exits with an error | https://docs.npmjs.com/cli/v12/using-npm/config | npm 12 | 2026-12-31 |
| `npm ci` stops on a mismatch and never writes the lock file | https://docs.npmjs.com/cli/v12/commands/npm-ci | npm 12 | 2026-12-31 |
| `npx` assumes yes without a terminal or in CI; `--no` | https://docs.npmjs.com/cli/v12/commands/npm-exec | npm 12 | 2026-12-31 |
| pnpm: `allowBuilds`, `strictDepBuilds`, most bad versions are found within hours; `trustPolicy` | https://pnpm.io/supply-chain-security | pnpm 12 | 2026-12-31 |
| pnpm: `minimumReleaseAge` 1440 minutes, strict only when set by you | https://pnpm.io/settings/dependency-resolution | pnpm 12 | 2026-12-31 |
| pnpm: a lock file that needs a change fails in CI | https://pnpm.io/cli/install | pnpm 12 | 2026-12-31 |
| Yarn: `enableScripts` off, `npmMinimalAgeGate` `1d` | https://yarnpkg.com/configuration/yarnrc | Yarn 4 | 2026-12-31 |
| Yarn: `--immutable` is the default in CI | https://yarnpkg.com/cli/install | Yarn 4 | 2026-12-31 |
| Bun: `trustedDependencies`, `minimumReleaseAge` in seconds, `bun ci` | https://bun.com/docs/pm/cli/install | current | 2026-12-31 |
| pip: `--uploaded-prior-to`, `--only-binary`, `--require-hashes`; `--extra-index-url` has no priority and is unsafe for private names | https://pip.pypa.io/en/stable/cli/pip_install/ | 26.3 | 2026-12-31 |
| uv: `exclude-newer = "7 days"`; needs an upload time | https://docs.astral.sh/uv/concepts/resolution/ | current | 2026-12-31 |
| uv: `no-build` | https://docs.astral.sh/uv/reference/settings/ | current | 2026-12-31 |
| uv: first index wins, against dependency confusion | https://docs.astral.sh/uv/concepts/indexes/ | current | 2026-12-31 |
| Cargo: `registry.global-min-publish-age`, default 0, respected from 1.100 | https://doc.rust-lang.org/cargo/reference/config.html | 1.101 | 2026-12-31 |
| Cargo: `--locked` | https://doc.rust-lang.org/cargo/commands/cargo-build.html | 1.101 | 2026-12-31 |
| Bundler: `cooldown`; most bad gems are found within days | https://guides.rubygems.org/cooldown/ | current | 2026-12-31 |
| Composer: no plugin runs unless `allow-plugins` names it | https://getcomposer.org/doc/06-config.md | current | 2026-12-31 |
| Composer: only scripts of the root package run | https://getcomposer.org/doc/articles/scripts.md | current | 2026-12-31 |
| Go: neither fetching nor building runs package code | https://go.dev/blog/supply-chain | March 2022 | 2026-12-31 |
| NuGet: `--locked-mode` | https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files | current | 2026-12-31 |
| NuGet: package source mapping | https://learn.microsoft.com/en-us/nuget/consume-packages/package-source-mapping | current | 2026-12-31 |
| Dependabot waits three days for version updates, not for security updates | https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference | current | 2026-12-31 |
| Language models invent package names | https://arxiv.org/abs/2406.10279 | abstract | 2026-12-31 |
| Malware that reacts when the stolen token is revoked; isolate first, leave the machine on, save evidence, clean, then revoke with publishing tokens first; rebuild runners; a trojaned version carried a valid attestation; start entries in agent and editor settings | https://isc.sans.edu/diary/33218 | 5 August 2026 | 2026-12-31 |
| In one wave the reaction deleted the home folder | https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/ | section on 11 May 2026 | 2026-12-31 |

Judgement, not a source: how a package name is checked, how many days to wait, and what to look for in a lock file's diff.
