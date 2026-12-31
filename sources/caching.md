| Claim | Source | Version | Checked |
|---|---|---|---|
| Caches may guess a lifetime; `no-cache` and `no-store`; `Set-Cookie` does not stop caching; `Authorization` and the three directives that allow reuse | https://www.rfc-editor.org/rfc/rfc9111 | RFC 9111, sections 3.5, 4.2.2, 5.2.2, 7.3 | 2026-12-31 |
| `stale-while-revalidate` | https://www.rfc-editor.org/rfc/rfc5861 | RFC 5861 | 2026-12-31 |
| `CDN-Cache-Control` | https://www.rfc-editor.org/rfc/rfc9213 | RFC 9213 | 2026-12-31 |
| `s-maxage` disables `stale-while-revalidate` | https://developers.cloudflare.com/cache/concepts/cache-control/ | current | 2026-12-31 |
| Cloudflare decides by file extension and skips responses with `Set-Cookie` by default | https://developers.cloudflare.com/cache/concepts/default-cache-behavior/ | current | 2026-12-31 |
| Personal pages stored under a file-like address; check of extension against content type | https://developers.cloudflare.com/cache/cache-security/cache-deception-armor/ | current | 2026-12-31 |
| `private` instead of `Vary: Cookie`; `immutable` | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching and https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control | current | 2026-12-31 |
| Redis: `noeviction` is the default policy and makes writes fail when memory is full | https://redis.io/docs/latest/develop/reference/eviction/ and https://github.com/redis/redis/blob/unstable/redis.conf | current | 2026-12-31 |
| Duplicate call suppression in Go | https://pkg.go.dev/golang.org/x/sync/singleflight | current | 2026-12-31 |
| Cloudflare removes the cookie and stores the page when a rule sets a fixed edge lifetime; `BYPASS` and `MISS` | https://developers.cloudflare.com/cache/concepts/cache-behavior/, https://developers.cloudflare.com/changelog/post/2026-05-26-bypass-status-for-uncacheable-responses/ | current | 2026-12-31 |
| Cloudflare heeds `Vary` only where a cache rule switches it on | https://developers.cloudflare.com/changelog/post/2026-07-02-vary-for-cache-rules/ | current | 2026-12-31 |
| "Invalidate" may go on serving old content, "purge" does not | https://developers.cloudflare.com/changelog/post/2026-09-28-cache-invalidation/ | current | 2026-12-31 |
| Redis: `SET` removes the lifetime, `KEEPTTL` keeps it | https://redis.io/docs/latest/commands/set/ | current | 2026-12-31 |
| Redis: `volatile-*` acts like `noeviction` when no key has a lifetime | https://redis.io/docs/latest/develop/reference/eviction/ | current | 2026-12-31 |
