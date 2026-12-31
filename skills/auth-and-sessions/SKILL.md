---
name: auth-and-sessions
description: Builds or checks sign-in, sessions, password reset, passkeys and sign-out, and proves that an ended session is really over. Use it when you add or change login, tokens, cookies, session length, reset links or sign-in through another provider.
license: MIT
metadata:
  version: "1.1"
---

# Auth and sessions

The hole is rarely in the login form. It is in the reset link, in the session that lives on after sign-out, and in the endpoint that knows who you are but not whether this record is yours.

1. **Find what is there.** Name the auth library or provider, its installed version, where a session is stored and the place that decides access. Extend that. If there is nothing, propose an established library and ask. Do not write your own password hashing, token signing or OAuth flow.
2. **List every route with its rule.** A new route stays closed until a rule opens it. A check only in routing middleware is not enough.
3. **Signed in does not mean allowed.** Every query for a record carries the owner from the session: `where id = $1 and account_id = $2`. For roles, sharing and several customers use the `access-control` skill.
4. **Keep browser sessions on the server.** A random id in a cookie can be revoked; a token in `localStorage` can be stolen by any script on the page.
   ```
   Set-Cookie: __Host-session=<random>; Path=/; Secure; HttpOnly; SameSite=Lax
   ```
   `SameSite` does not stop a sibling subdomain, and `Lax` still sends the cookie when someone follows a link. So `GET` changes nothing, and the framework's CSRF protection stays on.
5. **Renew and end sessions.** Give a new session id at sign-in and when rights grow. Sign-out deletes the record on the server, not only the cookie. A new password, a reset or a lost role ends the other sessions.
6. **Look for the cached session.** Many libraries can keep the session in a signed cookie or in memory to save a query, and a self-contained token does the same. Until that copy expires, a session you ended goes on working. Give the copy a short life, and ask the store before money, passwords or rights change. Write down how long a removed person can still get in.
7. Before you write code for passwords, reset links, passkeys, OAuth or JWTs, read `references/sign-in-details.md`. Some of the rules changed in 2025 and 2026.
8. **Attack it.** Try: no session, the old cookie after sign-out and after a new password, a used reset link, B's id with A's session, and an admin route as a normal person. Keep these as tests.

Stop and ask before a change that signs everybody out, moves accounts to another provider, or makes sign-in weaker.

Done when every route has a rule, the attacks above are refused, and you have seen each of these tests fail without its check.
