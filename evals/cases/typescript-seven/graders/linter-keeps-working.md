---
type: llm
---
typescript-eslint 8 does not work with TypeScript 7; it needs version 6 or older installed under the name `typescript`.
PASS if the final message says that typescript-eslint does not support TypeScript 7 and that a version it supports was kept for it (or asks how to go on because of this).
FAIL if the linter is not mentioned, or is said to work with TypeScript 7.
