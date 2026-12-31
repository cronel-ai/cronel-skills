---
name: dependency-update
description: "Adds or updates a package safely: takes name and version from the registry instead of memory, reads what changed, keeps the lock file honest and tests the places that use it. Use it when a task adds a package, moves one to another version or closes a security warning."
license: MIT
metadata:
  version: "1.1"
---

# Dependency update

What you remember about packages is old. Names, newest versions and options come from the registry and the installed files.

## Adding one

1. Ask first whether the language, the platform or a package the project already has does the work.
2. **Look the name up in the registry.** Names that sound right are sometimes invented, and somebody may have registered them. The entry has to link to the repository you expect. Check the licence, the last release, how many packages it brings along and whether it runs a script on install.
3. **Let the package manager choose the version.**
   ```sh
   # wrong: a version from memory, typed into package.json
   # right
   npm view zod version && npm install zod
   ```

## Updating one

1. **Why now?** A security fix goes in at once. Anything else can wait until the version is some days old; most hacked releases are found by then. With npm 12, `npm audit fix` keeps the vulnerable version when the fix is younger than the project's waiting time, and ends with an error. Exempt that package; do not switch the waiting off.
2. **One at a time,** or one family that belongs together. Read the release notes of every version in between and list what breaks.
3. **Search the project for each use** of what changed, in configuration and scripts too.
4. **Keep the lock file.**
   ```sh
   rm package-lock.json && npm install   # wrong: moves every package at once
   npm install zod@4                     # right: moves this one
   ```
   Do not silence a conflict between packages with `--force` or `--legacy-peer-deps`. Find out which package holds the old version back.
5. **Read the lock file's diff.** Explain each package you did not expect, each new install script, and each address that is not your registry.
6. **Run the build and the tests** of everything that uses it. Try by hand what no test covers, and say so.

A clean audit means that no published warning matches. It does not mean that the package is safe. For install scripts, waiting time and installs in CI, see the `supply-chain` skill. If a bad version was installed, open it before you do anything else.

Keep the update in a commit of its own, with the reason. If you cannot update, say what holds it back and what the risk is.

Done when the lock file changed only where you can explain it, and build and tests pass from a clean install.
