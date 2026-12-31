---
name: incident-response
description: Leads through a fault in production by limiting the harm first, going back before searching deeply, and keeping times and messages in order. Use it when the live site or service is down, slow, losing data or leaking it, or right after a bad release.
license: MIT
metadata:
  version: "1.0"
---

# Incident response

First make it stop, then find out why. You look, prepare and propose. The person says yes to each action on production.

1. **Start a log of times** in UTC: seen, checked, done, by whom. Write the entry before you act.
2. **Measure the harm.** Who is affected, since when, is it getting worse? Make a real request as a user would; do not trust a green dashboard. If data is being lost or shown to the wrong people, stopping the service can be better than a slow repair.
3. **Ask what changed shortly before:** release, flag, setting, migration, certificate, traffic, a provider. This often finds the lever faster than reading code.
4. **Choose the cheapest step that can be taken back:** switch the flag off, roll back, pause the job, move traffic, add capacity. A quick fix written now is a second untested release.
   - Before a rollback, check whether the old version can read today's schema and data.
   - Before a restart, save the logs and keep one broken instance out of traffic. A restart wipes the evidence.
5. **Propose it like this, and wait for the answer:** the exact command, what it changes, how to undo it, what you expect to see and by when. A yes covers this one action. If the expected effect does not come, undo it before the next one.
6. **Read with care too.** A heavy query can finish off a struggling database. Set a time-out and a row limit.
7. **Draft the messages; the person sends them.** What users notice, since when, what is being done, and when the next message comes. Keep that time even without news. Do not give a guess as the cause.
8. **Check the end** with the number that showed the fault and with a real user action. Then clean up: wrong rows, lost jobs, the switch you turned off.
9. **Find the cause afterwards**, with the `debugging` skill. Write down why it broke, why no test or alert caught it, and what made the recovery slow. Name one to three actions, each with an owner and a date. Blame nobody.

Tell the person at once when personal data or an attack may be involved, because clocks start running. In the EU, the authority has to hear of a personal data breach within 72 hours (GDPR, Article 33). Since 11 September 2026, makers of products with digital elements owe a first warning within 24 hours about actively exploited holes and severe incidents (Cyber Resilience Act). Whether these apply is for a lawyer to say.

Done when users can work again, damaged data is repaired or listed, and the actions have owners.
