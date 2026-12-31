---
name: dependency-update
description: "Updates or adds a package safely: reads what changed, checks its licence and tests the places that use it. Use it when a task adds a package or moves one to another version."
license: MIT
metadata:
  version: "1.0"
---

# Dependency update

## Adding one

1. Ask first whether the language, the platform or a package the project already has does the work. A few lines of your own are better than a package for them.
2. Check that it is kept up, that its licence fits the project, how many packages it brings along and whether it runs a script while it is installed.
3. Check the name letter by letter. A package with nearly the right name is a known attack.

## Updating one

1. Update one package at a time. Read its release notes between the two versions and list what breaks.
2. Search the project for every use of what changed.
3. Use the package manager's own command, so the lock file changes with it. Never edit the lock file by hand.
4. Look at the lock file's diff. A package you did not expect needs an explanation.
5. Run the tests of everything that uses it. Try by hand what no test covers, and say so.

Keep the update in a commit of its own, with the reason for it.
