| Claim | Source | Version | Checked |
|---|---|---|---|
| Passwords: 15 characters as single factor, 8 with a second factor, allow 64, no composition rules, no periodic change, compare with a blocklist | https://pages.nist.gov/800-63-4/sp800-63b.html | SP 800-63B-4, section 3.1.1 | 2026-12-31 |
| Recovery codes are stored hashed, used once and limited in guesses | https://pages.nist.gov/800-63-4/sp800-63b.html | SP 800-63B-4, section 4.2 | 2026-12-31 |
| `__Host-` needs `Secure`, `Path=/` and no `Domain`; `Lax` cookies go with cross-site top-level navigation; same-site is decided by the registered domain | https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/ | draft, in the RFC Editor queue | 2026-12-31 |
| Python `bcrypt` raises `ValueError` above 72 bytes; before that it cut the password | https://github.com/pyca/bcrypt/blob/main/CHANGELOG.rst | 5.0.0 | 2026-12-31 |
| WebAuthn Level 3 is a Recommendation of 25 August 2026; related origins; no personal data in the user handle; counter stays zero when not supported | https://www.w3.org/TR/webauthn-3/ | Level 3 | 2026-12-31 |
| PKCE, exact redirect matching, no password grant, implicit not advised, refresh token rotation | https://www.rfc-editor.org/rfc/rfc9700 | RFC 9700 | 2026-12-31 |
| Only `iss` and `sub` together identify a person | https://openid.net/specs/openid-connect-core-1_0.html | Core 1.0, section 5.7 | 2026-12-31 |
| Verify the algorithm, issuer and audience of a JWT | https://www.rfc-editor.org/rfc/rfc8725 | RFC 8725 | 2026-12-31 |
| `kid`, `jku`, `x5u` are possible attacker input | https://datatracker.ietf.org/doc/draft-ietf-oauth-rfc8725bis/ | draft 10, in the RFC Editor queue | 2026-12-31 |
| Checks in the routing layer should not be the only ones | https://nextjs.org/docs/app/guides/authentication | current | 2026-12-31 |
| Object-level access checks (background reading, no text taken) | https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/ | 2023 | 2026-12-31 |
