---
name: safe-deploy
description: Brings a change live in small steps, with a health check, a limit that means going back, and a way back that was tried, and only after the person has said yes. Use it when something is about to go to production or staging, or when you plan the order of a schema change, new code and a feature flag.
license: MIT
metadata:
  version: "1.1"
---

# Safe deploy

Two questions come before every deploy: how will we notice within minutes that it is bad, and how do we go back? Without an answer, do not start.

**Nothing goes live without the person's yes.** Ask with the facts: which commit, which environment, what users will notice, how to go back. A yes counts for this version and this environment, once. A yes for staging is not one for production.

1. **Use the way the project already deploys.** Read its scripts and pipeline. Do not start a second way by hand.
2. **See what goes out.** Ask the running service for its version, then `git log --oneline <live commit>..<new commit>`. Often other people's work rides along. Name it in the question.
3. **Put it in order.** For a while the old and the new version run at the same time, also with one server: open browser tabs, waiting jobs and cached values are old.
   - settings and secrets before the code that reads them;
   - additions to the schema before the code that uses them, removals one release after the last use (`database-migration` skill);
   - the reader of a new message or field before its writer;
   - a risky change behind a flag that is off, so that going live and switching on are two events.
4. **Write the way back before you start.** Going back to the old image brings back the code only, not the schema and not the data. Ask: can the old version read what the new one has written? If not, going back is not a way out; plan the switch-off by flag or a repair forward, and tell the person.
5. **Set the limits beforehand:** which errors, which slowness, which business number (orders per minute), and for how long. Numbers chosen while watching always look fine.
6. **Start small:** one instance, a small share of users or your own team. Compare the new version with the old one over the same minutes, not with yesterday. Wait for enough real use, including the hourly job.
7. **Check from the outside.** A green health check means that the process answers. See that the new version answers, and go once through the most important journey.
8. **When a limit is crossed, go back first** and look for the cause afterwards. If the person agreed to this beforehand, do not wait for a second yes.

Before a rollout on Kubernetes, read `references/kubernetes.md`; on Vercel, `references/vercel.md`.

Done when the live version is the one you meant, the limits held for the agreed time, and the person knows what went out, what was checked, and when the flag and the old code will be removed.
