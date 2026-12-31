# Sign-in details

Read the part you are changing. The project's own rules, or a law it works under, may ask for more.

## Passwords

- NIST changed its advice in 2025 (SP 800-63B-4): at least 15 characters when the password is the only factor, 8 when there is a second one. Allow at least 64. No rules about capitals and symbols, no forced change every few months. Compare new passwords with a list of leaked and common ones.
- bcrypt uses only the first 72 bytes. Python's `bcrypt` 5.0 raises an error for longer input; older versions cut it silently. For new code take the library's Argon2id defaults, and rehash at the next sign-in when the settings change.
- Slow down guesses per account and per source, and count them in a store that all instances share. Take the source address from your own proxy; a client can write `X-Forwarded-For` itself. A hard lock lets anybody lock out somebody else.
- Sign-in, sign-up and reset give the same answer, in about the same time, whether or not the account exists. When there is no account, hash a dummy password anyway.

## Reset and change of address

- The token is random (32 bytes), stored only as a hash, tied to one account, used once, and old after minutes or hours. A new request cancels the earlier token.
- Build the link from a configured address. If you build it from the request's `Host` header, an attacker chooses where the token goes.
- Opening the link must not use the token up. Mail scanners open links. Use it when the form is submitted.
- Afterwards end the other sessions and send a notice. A reset does not skip the second factor.
- For a new email address: ask for the password or passkey again, confirm the new address, tell the old one.

## Passkeys

- WebAuthn Level 3 became a W3C Recommendation in August 2026. Use a server library for it. Check the challenge (made on the server, used once), the origin and the RP ID.
- Decide the RP ID early. Passkeys belong to it, so moving to another domain leaves them behind. Level 3 adds related origins for a few domains of the same owner.
- `user.id` is a random value. It must not hold an email address or a name.
- Many authenticators always report a signature counter of 0. Do not reject those. A counter that goes backwards is a warning, not proof.
- Allow several passkeys per account and offer a way back in. The weakest way back decides how strong the account is, so protect it like the front door: one-use codes, stored as hashes, with limited guesses.

## OAuth and OpenID Connect

- Use the authorization code flow with PKCE (`S256`), also for apps with a server. RFC 9700 (2025) advises against the implicit flow and rules out the password grant.
- Compare redirect addresses exactly. No patterns.
- Recognise a person by `iss` and `sub` together. An email address can change or be given to someone else. Do not join a provider login to an existing account only because the email matches; let the person sign in to the old account first.

## JWTs

- Fix the accepted algorithms in your code; do not take them from the token. Check `iss`, `aud` and `exp`. An ID token is not an access token.
- Treat `kid`, `jku` and `x5u` as input from an attacker: no file path, query or web request built from them.
- A JWT works until it expires. Keep access tokens short, make the refresh token revocable and replace it at every use. When an old refresh token comes back, end the whole session.

```ts
// wrong: decodes, checks nothing
const user = decode(token);
// right (jose)
const { payload } = await jwtVerify(token, keys, {
  algorithms: ["ES256"], issuer: "https://login.example.com", audience: "orders-api",
});
```
