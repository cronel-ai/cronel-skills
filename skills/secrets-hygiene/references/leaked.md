# When a secret has leaked

The common mistake is the order: people clean the Git history while the key still works. Copies exist the moment it is pushed. Make the key useless first, unless malicious code ran on a machine that held it; then start with the next section.

## The key was visible somewhere

1. **Tell the person.** Which secret (its name, not its value), where it is, since when, and who could read that place.
2. **Revoke or replace it.** This is the person's step, or needs their yes. If production uses the key: create a new one, deploy it, check that it works, then switch off the old one. That should take minutes. When the key opens money or customer data, propose to switch it off at once and accept the outage. They decide.
3. **Look for use.** Read the provider's access log from the first day it was exposed. Ask what the key could reach, and whether someone made new keys, users or webhooks with it. If personal data was within reach, use the `incident-response` skill; legal time limits may already be running.
4. **Find the other copies.** CI logs, container images, published packages, source maps, error tracker, chat, tickets, forks, other repositories. The same value is often used in a second place.
   ```sh
   gitleaks git --redact -v .            # without --redact it prints what it finds
   git log --all --oneline -- .env       # when did this file exist
   ```
5. **Then think about history.** After the key is dead, GitHub itself says that rewriting is usually not needed. It is worth it for things you cannot revoke, such as personal data. The price: every commit id after that point changes, open pull requests suffer, and one old clone that pushes brings it all back. Forks, pull request references and cached pages keep the old commits; for those you need the host's support. The person decides. Never force-push on your own.
6. **Close the door.** Move the value to the right place, add the scanner to CI, and turn on push protection.

## Malicious code ran on the machine

A bad package, an infected repository, an unknown program. In 2026 some of these left a background program behind. It asked the code host every minute whether the stolen token still worked, and struck when it did not: one deleted the home folder.

1. **Cut the network, leave the machine on.** Without an answer the program does nothing, and nothing more gets out. The person does this.
2. **Stop working there,** you too.
3. **Save evidence:** new start entries, changed agent and editor settings, the package, all with times. Read it, run none of it.
4. **Remove the background program.** The person's step, or with their yes.
5. **Now revoke, from a clean machine,** everything the code could read, not only the key you know of. Begin with tokens that can publish packages.
6. **Rebuild the machine.** A CI runner that is already gone cannot react; there, revoke at once.

Then go on with step 3 of the first list.

## Facts that changed

- Gitleaks replaced `detect` and `protect` with `git`, `dir` and `stdin` in 8.19. Its author now ships only security fixes and works on a successor, Betterleaks. Use what the project has; do not switch tools during an incident.
- `git filter-repo` has `--sensitive-data-removal` since 2.47. Older guides miss it.
- GitHub push protection is on by default for people who push to public repositories. For a private repository somebody has to enable it.
- npm removed classic tokens in November 2025. Granular tokens can carry an end date; set one. For CI, trusted publishing needs no stored token.

## What to write down

Name of the secret, where it was, from when to when, time of revocation, what the access log showed, copies found, and what stops it next time. No part of the value, not even the first characters.
