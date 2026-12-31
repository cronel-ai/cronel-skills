---
name: secure-coding
description: Closes the holes that working code usually leaves open, such as a second way in, a check that lets people through when it fails, a default secret, or a protection switched off to silence an error. Use it when code takes input from outside or touches files, commands, queries, web addresses, secrets or permissions.
license: MIT
metadata:
  version: "1.1"
---

# Secure coding

You know the usual rules. These are the places where working code still stays open. If the project has its own helper for one of them, use that.

1. **Never switch a protection off to make an error go away:** `verify=False`, `csrf_exempt`, `chmod 777`, rights of `*`, any origin accepted together with cookies. Find the cause or ask.
2. **No default for a secret.** The program stops at start instead.
   ```ts
   const key = process.env.JWT_SECRET || "dev-secret";   // wrong: production runs with it
   if (!process.env.JWT_SECRET) throw new Error("JWT_SECRET is missing");   // right
   ```
3. **When a check cannot answer, the answer is no.** Read every `catch`, time-out and empty result around it. A missing role, an undefined filter or a service that is down lets nobody through.
4. **Find the other way in.** Search for everything else that reaches what you protected: bulk route, import, export, job, old version, admin tool. Check every id in the request, also those in the body.
5. **Use exactly what you checked.**
   ```py
   str(path.resolve()).startswith("/data/user-1")      # wrong: user-10 passes too
   path.resolve().is_relative_to("/data/user-1")       # right; then open the resolved path
   ```
   For a web address from outside, refuse redirects and connect to the address you checked; a second lookup can give another one. For a code, coupon or balance, put the condition into the write (`… where id = $1 and used_at is null`) and look at the number of changed rows.
6. **Know what placeholders do not cover.** Column names and sort order come from a fixed list of yours. An argument list keeps the shell out, but a value that begins with `-` is still an option; put `--` before it, or refuse it.
7. **Name the fields you accept.** `update(req.body)` lets the sender set `role` or `price`.
8. **Make limits hold in production.** A counter in memory starts again with each release and counts separately in each instance. Limit the size before you read the body. Believe `X-Forwarded-For` only as far as your own proxy wrote it.

**Prove it with two tests:** the misuse is refused, and the honest use still works. Take the check out once; the first test has to fail.

Done when both tests exist for each point you touched, and you have named the holes you saw and did not close.
