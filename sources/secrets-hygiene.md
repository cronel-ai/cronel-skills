| Claim | Source | Version | Checked |
|---|---|---|---|
| Revoke first; after that a history rewrite is usually not needed; what a rewrite breaks; forks, cached views and pull requests keep the commits | https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository | current | 2026-12-31 |
| `--sensitive-data-removal` needs git-filter-repo 2.47 | https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository | 2.47 | 2026-12-31 |
| Push protection for users is on by default and covers public repositories; for repositories it is off by default | https://docs.github.com/en/code-security/concepts/secret-security/push-protection | current | 2026-12-31 |
| Build arguments and environment variables persist in the image; `--mount=type=secret,env=` | https://docs.docker.com/build/building/secrets/ | current | 2026-12-31 |
| `NEXT_PUBLIC_` values are inlined at build time | https://nextjs.org/docs/app/guides/environment-variables | current | 2026-12-31 |
| `VITE_` values end up in client code | https://vite.dev/guide/env-and-mode | current | 2026-12-31 |
| `EXPO_PUBLIC_` values are readable in the compiled app | https://docs.expo.dev/guides/environment-variables/ | current | 2026-12-31 |
| Publishable keys may be public, secret and restricted keys not | https://docs.stripe.com/keys | current | 2026-12-31 |
| Gitleaks: `git`, `dir`, `stdin` since 8.19, `--redact`, security patches only, successor named | https://github.com/gitleaks/gitleaks | README on main | 2026-12-31 |
| npm supports only granular tokens since November 2025 | https://docs.npmjs.com/about-access-tokens/ | current | 2026-12-31 |
| Trusted publishing with OIDC | https://docs.npmjs.com/trusted-publishers/ | current | 2026-12-31 |
| Short-lived cloud credentials from CI with OIDC | https://docs.github.com/en/actions/concepts/security/openid-connect | current | 2026-12-31 |
