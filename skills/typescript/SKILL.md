---
name: typescript
description: Writes TypeScript whose types tell the truth, with data from outside checked at the border, no any, states modelled as unions and settings that fit the installed compiler. Use it when you write or fix .ts or .tsx code, get a type error you are tempted to cast away, change tsconfig or upgrade the compiler.
license: MIT
metadata:
  version: "1.1"
---

# TypeScript

A type is a claim, not a check. When the program runs the types are gone, so data from outside has the type you wrote only if some code looked at it.

1. **Look at the project first:** the installed compiler version, the tsconfig with everything it `extends`, and the script that checks types. Versions 6 and 7 changed defaults and removed options that you may remember as normal. Read `references/config.md` before you edit a tsconfig or upgrade.
2. **Check data where it comes in:** a response, `JSON.parse`, environment variables, local storage, a JSON column, a queue message, a form, URL parameters.
   ```ts
   const user = (await res.json()) as User;        // wrong: a wish
   const user = UserSchema.parse(await res.json()); // right: throws on bad data
   ```
   Use the schema library the project has, and derive the type from the schema. Without one, write a function that takes `unknown`. Inside the border, do not check again.
3. **No `any`, including the hidden kind.** `JSON.parse()` and `res.json()` return `any`, and it spreads silently. Give the value `unknown` and narrow it. If a line has to be silenced, use `@ts-expect-error` with a reason; unlike `@ts-ignore`, it reports itself when it is no longer needed.
4. **Model states as a union, not as optional fields:**
   ```ts
   type Load =
     | { status: "loading" }
     | { status: "ready"; user: User }
     | { status: "failed"; error: Error };
   ```
   Close each `switch` over it with `default: { const unhandled: never = state; throw new Error(String(unhandled)); }`. A new case is then a compile error, and an unknown value from a newer server is not ignored.
5. **Fix the type where it is wrong, not where the error shows.** A cast at the call site leaves every other caller broken. Check a constant with `satisfies`, which keeps the exact type; `as` skips the check.
6. **Read `references/types-that-lie.md`** when you write a type guard, pass an object to a client or a log, or read by index or key.

Check it:

- Run the type check over the whole project. Vite, most test runners and Node remove the types without checking them, so a green test run says nothing about types.
- Search your change: `git diff -U0 | grep -nE '^\+.*(\bany\b|\bas [A-Z]|as unknown as|@ts-|[a-z)\]]!)'`. Remove each hit or be able to explain it.

Done when the check passes for the whole project, no setting was loosened to get there, and each border has a parser.
