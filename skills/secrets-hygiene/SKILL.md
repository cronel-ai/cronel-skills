---
name: secrets-hygiene
description: Keeps passwords, keys and tokens out of code, commits, logs, images and browser bundles, and handles one that leaked. Use it when you add an API key or environment variable, set up CI or a container, or find a secret where it should not be.
license: MIT
metadata:
  version: "1.1"
---

# Secrets hygiene

A secret that others could read is no longer secret, even if you delete it a minute later. Your own terminal output counts: it is stored with the session.

1. **Check without printing.**
   ```sh
   # wrong: the value lands in the transcript
   cat .env; echo "$API_KEY"; env | grep KEY
   # right: is it set, which names exist, which files match
   [ -n "$API_KEY" ] && echo set || echo missing
   grep -oE '^(export )?[A-Z_][A-Z0-9_]*=' .env
   git grep -lE '[sr]k_(org_)?live_|BEGIN [A-Z ]*PRIVATE KEY'
   ```
   Do not open a file with secrets to "have a look". Ask for the names you need.
2. **Know the kind.** Some keys are made to be public, such as a payment provider's publishable key. The provider's documentation says which. Everything else stays on the server.
3. **Put it where it belongs.**
   - Your machine: an ignored file, plus `.env.example` with every name and a dummy value.
   - CI: short-lived credentials through OIDC when the cloud or registry offers it; otherwise the CI's secret store.
   - Production: the platform's secret manager, given to the program when it starts.
   The program stops at start when one is missing and prints its name, not its value.
4. **Watch the bundle.** `NEXT_PUBLIC_`, `VITE_` and `EXPO_PUBLIC_` copy the value into code that everybody can download. Adding the prefix because the variable was `undefined` in the browser publishes it. Call the provider from your server instead.
5. **Watch the image.** Values in `ARG` and `ENV` stay in the image, and `COPY . .` takes `.env` and `.git` along. Deleting them in a later layer does not help.
   ```dockerfile
   # wrong
   ARG NPM_TOKEN
   # right
   RUN --mount=type=secret,id=npm_token,env=NPM_TOKEN npm ci
   ```
6. **Watch the logs.** Errors from HTTP clients often carry the request with its `Authorization` header. Log chosen fields, not whole requests or errors. Pass secrets by file or standard input; other programs can see command-line arguments.
7. **Before each commit** read the list of files (`git status --short`), then scan what is staged with the project's scanner and its redact option.

**Found a leaked one?** Say so now, not at the end of the task, and open `references/leaked.md`. Revoke first; the history comes second.

**One exception:** malicious code ran on a machine that held the key, for example from a bad package. Some of it waits for the key to stop working and then does its damage. So first have that machine taken off the network, still running. Then revoke, from another one.

Done when a redacted scan is clean, the example file names every variable, and no value appeared in your output, code or commit.
