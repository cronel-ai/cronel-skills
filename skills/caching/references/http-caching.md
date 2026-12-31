# HTTP caching

## Which header

| Response | Header |
|---|---|
| Page or API answer for one person | `Cache-Control: private, no-cache` |
| Bank data, health data, tokens, one-time links | `Cache-Control: no-store` |
| File with a hash in its name | `Cache-Control: public, max-age=31536000, immutable` |
| Same page for everyone | `Cache-Control: public, max-age=60, stale-while-revalidate=300` |
| Same page, long at the CDN, short in the browser | `Cache-Control: max-age=0` and `CDN-Cache-Control: max-age=600`, if your CDN knows it |

## What the words do

- `no-cache` stores the answer and asks the server before each use. `no-store` is the one that keeps nothing.
- **No header does not mean no caching.** A cache may guess a lifetime. Set a header on every response, also on redirects and errors.
- **`Set-Cookie` does not stop a cache.** The standard says so. Cloudflare skips such responses by default. With a rule that sets a fixed lifetime at the edge, it removes the cookie and stores the page for everyone.
- **`Authorization` protects only until you add `public`, `s-maxage` or `must-revalidate`.** A shared cache may not reuse an answer to a request with that header, unless one of these three allows it. Requests that sign in with a cookie have no such protection at all.
- **`s-maxage` can switch off `stale-while-revalidate`.** It carries the meaning of `proxy-revalidate`, which forbids old answers in shared caches. Cloudflare documents this. Use `max-age` or `CDN-Cache-Control` with it.
- `Vary` names the request headers that change the answer: `Accept-Language`, `Accept-Encoding`, `Origin` when CORS answers differ. For personal pages `Vary: Cookie` is not a replacement for `private`. Many CDNs look only at some values of `Vary`. Cloudflare heeds it only where a cache rule switches it on.

## Another person's page in the CDN

It happens in three ways:

1. A framework or CDN rule caches by path, and the page differs by cookie.
2. The address looks like a file. A CDN may decide by extension: `/account/photo.css` reaches the app, the app ignores the extra part and shows the account page, and the CDN stores it for everyone. Answer "not found" for unknown paths, send `private` on personal pages, and turn on the check that extension and content type match.
3. A header that changes the answer is not in the key, for example a host or language header that the app trusts.

If it happened: purge first (at Cloudflare "purge", not "invalidate", which may go on serving the old page), then fix the header, then find out who could have seen what (`incident-response` skill).

## Look, do not assume

```sh
# the same address as A, as B and signed out; compare bodies and headers
curl -sS -D - -o a.html -b "$COOKIE_A" https://staging.example.com/account
curl -sS -D - -o b.html -b "$COOKIE_B" https://staging.example.com/account
curl -sS -D - -o none.html https://staging.example.com/account
```

Ask twice each. Look at `Age`, `Cache-Status` or the CDN's own header, `Cache-Control`, `Vary` and `Set-Cookie`. An `Age` above zero on a personal page is a leak until proven otherwise. At Cloudflare, a personal page should say `BYPASS` or `DYNAMIC`. `MISS` means it could have been stored. A local server has no CDN in front, so do this on the real path.

## Deploys

- Upload the new hashed files before the page that names them, and keep the old ones for some days. People have old pages open.
- Never cache the HTML of a single-page app for long. A wrong `max-age` in a browser cannot be purged; you wait until it ends.
- Check once that your purge really works, before you need it.
