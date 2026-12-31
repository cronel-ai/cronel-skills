# The way back

Checked with eas-cli 28.5.0. Every command below that is not marked as reading changes what users get: show it and ask first.

## First, two questions

1. **Is a rollout still in progress?** `eas update:list --branch <branch>` tells you (reads only).
2. **Did the bad update change data on the phone?** For example a new format in local storage or a database step. Then the older code may not cope with the new data, and going back makes it worse. Fix forward: publish a repaired update that reads both.

## Which command

| Situation | Command | What users get |
|---|---|---|
| Rollout in progress, the update is bad | `eas update:revert-update-rollout --group <id>` | the update from before; the group is deleted |
| Update is out to everybody, the one before was good | `eas update:rollback <group id>` | the one before is published again; without one, the code inside the build |
| You want a certain older update | `eas update:republish --group <id>` | that one |
| No older update is good | `eas update:roll-back-to-embedded --channel <name> --runtime-version <version>` | the code inside the build |

`update:rollback` accepts only the newest group of its branch and runtime version. Look the ID up; do not guess.

A rollback is itself an update: phones fetch it like any other, usually with a delay of two cold starts. Nobody is repaired at once. Tell that to whoever is waiting.

## Publishing during a rollout

Only one rollout can be in progress per branch, platform and runtime version. `eas update` then stops without publishing. Two ways on:

- **Finish or revert the rollout first**, then publish with a new share.
- **Replace it** with `--force-end-active-rollout` (eas-cli 24.9.0 or newer). The new update then goes to **all** users at once, not to the old share. Say that when you ask.

Do not add this flag to a script. It turns a safety stop into a release to everybody.

A rollout made with `eas channel:rollout` works with two branches. While it is in progress, `eas update --channel` is refused; name the branch with `--branch`. It ends with "republish and revert" (the new branch wins) or "revert" (the old one stays). Mixing them up sends the wrong code to everybody, so repeat the choice in plain words before you make it.

## What the app does by itself

`expo-updates` can catch a crash shortly after the start:

- The update never showed a first screen on this phone: it is marked as failed and the app goes back to the last one that worked.
- It did show a screen, now or earlier: the app only looks for a newer update for a few seconds, then crashes. It does not go back.
- The crash comes later than 10 seconds after the first screen: nothing is caught.

So this is a last net, not a plan. A wrong price or an empty list is no crash and is never caught.

## After the repair

1. Check on a phone that had the bad update, not on a fresh install.
2. Look at `eas update:view <group> --insights` (reads only) for the new group.
3. Write down what the test in step 4 of the skill missed, and add that check.
