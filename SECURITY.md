# Security

A skill is text that an agent obeys. We treat this repository like code that runs on your computer.

- No skill tells an agent to fetch a script from an address and run it. Package managers appear only where the task is about packages. No script inside a skill uses the network. `scripts/check.py` looks for this in every change.
- Every change is reviewed before it is merged, and the checks run on it.
- Install a fixed version, not the newest state of the main branch, and look at the difference before you update. The [`skill-audit`](skills/skill-audit/SKILL.md) skill describes how. Use it on us, too.

## Report a problem

If a skill could lead an agent to do harm, or you find something hidden in one, please do not open a public issue. Use **Report a vulnerability** on the Security tab of this repository.
