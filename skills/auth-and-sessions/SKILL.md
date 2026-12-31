---
name: auth-and-sessions
description: Builds or checks sign-in, sessions, password reset, passkeys and access rules, and proves that one person cannot open another person's records. Use it when you add or change login, tokens, cookies, roles or sign-out, or an endpoint that takes an id.
license: MIT
metadata:
  version: "1.0"
---

# Auth and sessions

The hole is rarely in the login form. It is in the endpoint that checks who you are and forgets to check whether this record is yours.

1. **Find what is there.** Name the auth library or provider, its installed version, where a session is stored and the place that decides access. Extend that. If there is nothing, propose an established library and ask. Do not write your own password hashing, token signing or OAuth flow.
2. **Put the owner in the query.**
   ```sql
   -- wrong: any signed-in person can read any invoice
   select * from invoices where id = $1;
   -- right: account_id comes from the session, not from the request
   select * from invoices where id = $1 and account_id = $2;
   ```
   Answer "not found", as for an id that does not exist. Do the same in lists, exports, downloads, jobs and nested paths: in `/projects/1/files/9`, does file 9 belong to project 1? A check only in routing middleware or a hidden button is not enough.
3. **List every route with its rule.** A new route stays closed until a rule opens it. On writes, take `role`, `owner_id` and `account_id` from the server, never from the body.
4. **Keep browser sessions on the server.** A random id in a cookie can be revoked; a token in `localStorage` can be stolen by any script on the page.
   ```
   Set-Cookie: __Host-session=<random>; Path=/; Secure; HttpOnly; SameSite=Lax
   ```
   `SameSite` does not stop a sibling subdomain, and `Lax` still sends the cookie when someone follows a link. So `GET` changes nothing, and the framework's CSRF protection stays on.
5. **Renew and end sessions.** Give a new session id at sign-in and when rights grow. Sign-out deletes the record on the server, not only the cookie. A new password, a reset or a lost role ends the other sessions. With self-contained tokens, write down how long a removed person can still get in.
6. For passwords, reset links, passkeys, OAuth or JWTs, read `references/sign-in-details.md`. Some of the rules changed recently.
7. **Attack it.** Make accounts A and B. For each endpoint try: B's id with A's session (read, change, delete), no session, the old cookie after sign-out, and an admin route as a normal person. Keep these as tests.

Stop and ask before a change that signs everybody out, moves accounts to another provider, or makes sign-in weaker.

Done when every route has a rule, the tests above are refused, and they fail when you take the owner condition out.
