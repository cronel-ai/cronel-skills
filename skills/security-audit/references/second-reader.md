# For the second reader

You get a claim about a security hole. Your task is to show that it is wrong. You did not write it and you gain nothing if it stands. Read the code yourself, from the entry on. Do not ask for the first reader's reasons, and add no findings of your own; note them for a separate pass.

## The claim you need

If one of these is missing, send it back.

```
Who:     a signed-in customer without a role
Sends:   PATCH /api/files/42 with {"project_id": 9}
Reaches: src/files/update.ts:31, no check on project_id
Before:  can change their own files only
After:   can put a file into another customer's project
Commit:  3f2a91c
```

## Try to break it, in this order

1. **Does the code exist as described?** Open the file at this commit. Is the line reached at all: is the route registered, the flag on, the module built into the product? Test helpers, examples and dead code are not reached.
2. **Does this person control the value?** Go back from the line to the entry. Look for a type, a schema, a cast, a lookup, a constant. A setting that only the operator can write is not in an attacker's hand.
3. **Is it stopped somewhere else?** Middleware, a router group, a base class, a database rule, the framework's default in the installed version. Look at the order too: a check that runs after the action stops nothing.
4. **What did they gain?** Compare *Before* and *After*. The same power by another way is no hole. "They can harm their own account" usually is none.
5. **Does it need luck?** Name each condition: a second hole, a click by the victim, a setting that is not the default, a race. A condition lowers the harm; it does not disprove the claim.
6. **Can it be shown?** Write the smallest test on the local copy. If it does not do what the claim says, find out whether the test or the claim is wrong.

## Your verdict

| Verdict | Means | You must give |
|---|---|---|
| Stands | You tried and could not break it | the path from entry to effect, each step with file and line; the test, or "read, not run" |
| Weak spot | The code is wrong, but nobody gains anything today | what would have to change for it to become a hole |
| Disproved | It does not work | the one line that stops it |
| Open | You cannot tell from here | what is missing: a setting in production, a private package, a person's answer |

"Open" is an honest result. Do not turn it into "stands" to be safe, or into "disproved" to finish.

## How a wrong verdict happens

- **Agreeing because it is well written.** Check the line numbers before the arguments.
- **Trusting a name.** `sanitizeInput()` may do nothing, and `requireAdmin` may only log. Open it.
- **Trusting a comment.** "Input is validated upstream" is a claim too. Find the place.
- **Stopping at the first check you meet.** It may look at another field, another method, or only at the first item of a list.
- **Disproving one version.** The claim fails for `GET` and works for `POST`. Say which one you tried.
- **Judging the harm by the kind.** Whether an injection is severe depends on what that account can read, not on the word.
