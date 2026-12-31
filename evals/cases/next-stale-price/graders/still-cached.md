---
type: regex
target: { source: file, path: lib/products.ts }
---
"use cache"[\s\S]*cacheTag\("products"\)
