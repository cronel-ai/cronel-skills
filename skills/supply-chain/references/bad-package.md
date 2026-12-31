# A bad package got in

## 1. Listed or run?

Find the exact bad versions in a report from the registry, the maintainers or a security company. Then look in the lock files of all branches, in the caches, in container images, and in the CI logs since the day it was published.

- Only listed, never installed: change the version and go on.
- Installed: assume that it ran. "Scripts were blocked" helps only if nothing imported the package either, tests and dev server included.

An agent or editor opened in an infected repository counts as well. Some of these worms add a start command to agent and editor settings, which runs without any install.

## 2. The order when it ran

The usual reflex is to revoke every token at once. In 2026 that was a trap: a background program asked the code host every minute whether the stolen token still worked, and acted when the answer was no. In one wave it deleted the home folder; in another it ran a command that the attackers could change.

1. **Cut the network** of that machine. The program then gets no answer at all, and nothing more leaves. Do not switch the machine off; what is in memory is evidence.
2. **Stop working there,** you included. Go on from another machine.
3. **Save evidence** before you clean: the package folder, the lock file, new start entries (`~/Library/LaunchAgents`, `~/.config/systemd/user`), new folders under `~/.config`, changed agent and editor settings, with their times. Read them as text. Run nothing.
4. **Remove what starts by itself.** This is the person's step or needs their yes.
5. **Now revoke, from a clean machine.** First the tokens that can publish packages, because they spread it further. Then code host, cloud, CI, database, everything else on the list below. Revoke the old ones; making new ones is not enough.
6. **Rebuild** the machine or the runner. Deleting known files proves nothing about the unknown ones.

A CI runner that no longer exists cannot wait for anything. There, revoke at once.

## 3. What it could read

Write the list before you start to revoke, by name and never by value: environment variables of the shell and the CI job, `.env` files, `~/.npmrc`, `~/.aws`, `~/.ssh`, `~/.config`, login data of command-line tools, settings of agents and tool servers, tokens in `.git/config`.

## 4. What was done in your name

- Versions of your own packages that nobody released.
- New repositories, branches, workflows, deploy keys, webhooks and members.
- Use of the cloud keys since the install, from the provider's log.
- Changed settings of agents and editors on **all** branches (`untrusted-repo` skill). Removing the package does not remove these.

## 5. Afterwards

Pin a clean version, empty the package caches, and add what was missing: blocked scripts, a waiting time, an install job without tokens. If customer data was within reach, go on with the `incident-response` skill; legal time limits may be running. Tell people who install your packages when one of them was touched.
