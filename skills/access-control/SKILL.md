---
name: access-control
description: Builds and tests the rules for who may see or change which record, so that one customer never reaches another's data. Use it when an endpoint takes an id, when you add roles, teams, sharing or a second customer, or when somebody saw something that was not theirs.
license: MIT
metadata:
  version: "1.0"
---

# Access control

Signed in does not mean allowed. The main route usually has its check; the hole is in the second id, the list, the export or the cached copy.

1. **Find the one place that decides,** and use it. If every route decides for itself, propose one function, such as `can(person, action, record)`.
2. **Take the person and the customer from the session.** When the address names the customer (`/acme/invoices/7`), check the membership on every request.
3. **Check every id, not only the first:** in the body, in filters, in lists of ids, in nested paths.
   ```sql
   -- wrong: the file is mine, but the target project may be anybody's
   update files set project_id = $1 where id = $2 and account_id = $3;
   -- right
   update files set project_id = $1
   where id = $2 and account_id = $3
     and exists (select 1 from projects p where p.id = $1 and p.account_id = $3);
   ```
4. **A missing customer is an error, not "all".** Some data layers drop a filter whose value is undefined (documented for Prisma 7), and the query returns everybody's rows. Refuse before the query.
5. **Decide per field** who may read it and who may set it. On writes, copy named fields; never pass the body on. On reads, leave the field out on the server, not only on the screen.
6. **Follow the copies.** Search index, cache keys, exports, file links, live updates, counts, suggestions, emails, reports, the old API version and the admin tool each need the same rule.
7. **Background work acts for a person.** Store who asked, and check again when it runs. A service that calls another passes on whose request it is.
8. **Taking away counts too.** After a removal or a smaller role, what still works: sessions, tokens, cached roles, open connections, shared links, waiting jobs? Close them, or write down how long they last.
9. **Same answer for "not yours" and "not there".**

Before you use row level security in Postgres as a second wall, read `references/postgres-row-security.md`; by default it does not bind the table's owner.

**Test with two customers** that have the same kind of records, and with each role. Loop over the list of all routes, so that a new one fails until it has a rule: read, list, change, delete, and a foreign id in the body.

Stop and ask before you widen access, let staff see customer data, or decide what happens to things a removed person shared.

Done when every route has a rule, foreign requests are refused, honest ones still work, and the tests fail when you take a condition out.
