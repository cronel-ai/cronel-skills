---
name: supply-chain
description: Sets up package installs so that a stranger's package cannot run code, slip in minutes after it was published, or change behind the lock file, and says what to do when a bad one got in. Use it when you set up installs on a machine or in CI, tighten package settings, or hear that a package was hacked.
license: MIT
metadata:
  version: "1.0"
---

# Supply chain

Installing a package can run its code, with your files and tokens. Most bad versions are found within hours or days. So run nothing on install, wait a little, and take only what the lock file names.

1. **Look at the version and the settings that are there.** Defaults changed in 2026, and the same number means days in npm, minutes in pnpm and seconds in Bun. Read `references/package-managers.md` before you write one.
2. **Block install scripts, then allow single packages.** Read the script, allow it for that version, and note why it is needed. Do not approve all to silence a warning. npm 12 only lists what it skipped; the missing build shows up later as a module that will not load.
3. **Let new versions wait** some days. For a security fix, exempt that one package; do not switch the setting off.
4. **In CI, install what the lock file says or fail.**
   ```sh
   npm install   # wrong in CI: repairs a mismatch without a word
   npm ci        # right: stops when package.json and the lock file differ
   ```
   The job that installs holds no token that can publish or deploy.
5. **A one-off tool is an install too.** `npx some-tool` fetches the newest version and runs it. Without a terminal, so in CI and usually for you, npm answers its own question with yes. Add the tool to the project, then:
   ```sh
   npx --no some-tool   # fails when it is not installed
   ```
6. **Check that a name is real before you add it.** Language models invent package names, and somebody may have registered them. Does the registry entry link to the repository you expect, and does that repository name this package?
7. **Tie private names to the private registry.** With pip's `--extra-index-url`, a public package with your internal name can win.
8. **Read green signs correctly.** An audit knows published warnings only; "0 vulnerabilities" says nothing about this morning's release. Provenance shows which workflow built a package, not that its source was clean; infected versions have carried a valid one.

Pinned actions belong to the `github-actions` skill, single updates to `dependency-update`.

**A bad version was installed?** Do not revoke tokens yet: some malware waits for exactly that. Ask the person to take the machine off the network and leave it running. Then read `references/bad-package.md`.

Stop and ask before you approve a script, exempt a package from waiting, or change a registry.

Done when a fresh checkout installs, builds and passes its tests with scripts blocked, every allowed script has a reason, and you have seen CI fail on a lock file that does not match.
