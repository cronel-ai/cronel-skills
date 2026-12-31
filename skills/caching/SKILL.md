---
name: caching
description: Decides whether a cache is worth it, then sets keys, lifetime and invalidation so that nobody sees old prices or another person's page. Use it when something slow is repeated often, when you set Cache-Control or a CDN rule, or when people see old or wrong data.
license: MIT
metadata:
  version: "1.1"
---

# Caching

A cache is a second copy of the truth. It makes a fast thing out of a slow one, and a wrong answer out of a right one.

1. **Try without.** Measure where the time goes. A missing index or one query per row is fixed at the source (`postgres-queries` skill). Go on only when the same answer is asked for often and changes seldom.
2. **Ask how old it may be.** That is a product question. Seconds for a counter, minutes for a list. Prices at checkout, stock, balances and access rights: do not cache, or read them again before the decision.
3. **Put everything that changes the answer into the key,** above all who is asking.
   ```python
   cache.get(f"dashboard:{page}")                                  # wrong
   cache.get(f"dashboard:v3:{tenant_id}:{user_id}:{lang}:{page}")  # right
   ```
   `v3` is the shape of the stored value; raise it when the code changes it. Better still, cache the part that is the same for everyone and check access outside the cache. A module-level variable or a memoised function on a server is a shared cache too.
4. **Invalidate after the commit, by deleting.** Before the commit, another request fills the cache with the old value again. Deleting is safer than writing the new value, because two writers can finish in the wrong order. A slow reader can still store an old value, so every entry also gets a lifetime.
5. **Protect the source when a popular entry ends.** Let one caller compute and the others wait (`singleflight` in Go, a short lock elsewhere), or serve the old value while one refreshes. Add some random time to lifetimes that start together.
6. **Think of the odd values.** Keep "not found" for a short time. Never store an error or half a result as a good answer. When the cache is down the feature must still work, and the database must stand the load.
7. **Give it a size and a rule for what to drop.** Redis refuses new writes when it is full unless you choose an eviction policy; the `volatile-*` ones refuse too when no key has a lifetime. A plain `SET` also removes the lifetime the key had: pass it again, or use `KEEPTTL`.
8. For browsers and CDNs read `references/http-caching.md` before you set a header.

Test with two accounts: A, then B, then signed out, on the same address. Change the data and look again. Sign out and press Back. Switch the cache off.

Done when nobody sees another account's data, a change shows within the agreed time, and you can show the time before and after with the share of hits. If the gain is small, take the cache out.
