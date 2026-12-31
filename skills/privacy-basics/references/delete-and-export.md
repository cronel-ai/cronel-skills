# Deletion and export

## Decide first

Go through the data map and give each row one of three answers. The person or their lawyer decides; you list.

- **Delete:** the default.
- **Keep for a named reason and time:** invoices, for example, often have to stay for years. Keep only the fields the reason needs, away from daily use.
- **Cut the link:** statistics may stay when nobody can be traced. Removing the name while the user id stays does not cut it.

## Deleting

1. Ask the person to confirm with their password or passkey. Consider a short waiting period, and say how long it is.
2. Write the request down first, with an id and a time. Everything after that is a job that can be repeated, because one of the systems will be down.
3. Go through the map system by system: database, files, search index, cache, email tool, analytics, support desk, error tracker. Record the result for each one.
4. End all sessions and API keys. Stop running subscriptions; ask what happens to paid time.
5. Shared content needs a rule: does a comment in somebody else's document disappear, or stay as "deleted user"?
6. Backups: usually they are not edited but expire. Say after how many days. Keep the list of deleted ids outside the backup and apply it again after every restore, or a restore brings people back.
7. Prove it with a test account: fill every feature, delete it, then search all systems for its email address and id.

```sql
-- Which tables point at users? Compare this with the map.
select conrelid::regclass as table_name, conname, confdeltype
from pg_constraint where contype = 'f' and confrelid = 'users'::regclass;
```

Columns that hold a user id without a foreign key do not show up here. Search the schema for them too.

## Exporting

- One file a program can read (JSON or CSV), with field names a person understands.
- Include what the person gave and what you recorded about them. Leave out other people's data: names in shared conversations, notes about third parties.
- Check who is asking. An export sent to the wrong person is a leak. Put it behind sign-in with a link that expires; do not attach it to an email.

## Time limits, for planning

A lawyer says which ones apply. Build it so that an answer takes days, not weeks.

| Where | Answer a person's request | Tell the authority about a leak |
|---|---|---|
| EU (GDPR) | one month; two more for complex cases if you say so within the first | 72 hours after noticing, unless a risk is unlikely |
| California (CCPA) | 45 calendar days; 45 more if you say so | ask the lawyer |
| Türkiye (KVKK) | 30 days | 72 hours after noticing (board decision 2019/10); the people affected as soon as reasonably possible |

An EU reform that touches these rules (procedure 2025/0360) was still in Parliament at the end of 2026. Check where it stands.

## After a leak

Do not delete logs or systems. Write down when it was noticed, which data, how many people. Tell the person responsible at once: the clock runs from noticing, not from understanding. Then use the `incident-response` skill.
