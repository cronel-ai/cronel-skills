---
name: error-handling
description: Finds swallowed errors, decides which to handle and which to let through, and makes retries, clean-up and the text the user reads right. Use it when code calls something that can fail, an error disappears without a trace, or you add a catch or a retry.
license: MIT
metadata:
  version: "1.1"
---

# Error handling

The usual fault is a `catch` that turns a failure into a normal-looking value, so the program goes on with wrong data.

1. **Search the change for swallowers:** empty `catch`, `except Exception: pass`, `_ = save()`, `let _ =`, `unwrap_or_default()`, `try?`, `rescue nil`, `|| true`, `.catch(() => [])`, a promise nobody awaits, a result nobody reads (`save` in Rails). Handle each one, pass it on, or write the reason next to it.
2. **Keep "failed to read" apart from "empty".** If a settings file cannot be read and you return defaults, the next save destroys the real one. The caller has to see three cases: a value, nothing there, could not tell.
   ```ts
   const rows = await load().catch(() => []);   // an outage looks like "no orders"
   const rows = await load();                   // let the caller decide
   ```
3. **Put each error where somebody can act on it:**
   - expected (not found, invalid input, sold out): a normal result, handled close by;
   - temporary (time-out, 429, 503): retry, see step 4;
   - a bug or a broken set-up: let it through to one place at the edge that logs it once.
   Catch the narrowest type. Add what you were doing and the id when you pass it on. Do not log and rethrow; one failure then shows up three times.
4. **Retry only what is temporary and safe to repeat.** A 400, 403 or "too large" fails the same way ten times; send it to where a person sees it. Limit the tries and the total time, wait longer each time with a random part, obey `Retry-After`. Retry in one layer: three layers with three tries make 27 calls.
5. **Think of the lost answer.** The call may have worked and only the reply got lost. The second try then says "not found" or "already used", and the user reads that it failed. Look up the state first.
6. **Walk the error path.** What stays behind if this call fails: a lock, a temporary file, a "busy" flag, a spinner? Clean-up that fails must not hide the first error. Make each call fail once in a test and check the state afterwards.
7. **Write for the user:** what did not work, whether their input is saved, what they can do now. Give a reference number from the log. Leave out stack traces, paths and SQL.

Before you write the `try`, read your language's part of `references/by-language.md`.

Done when the search from step 1 finds nothing without a reason, and a test shows each new error path with its state and its text.
