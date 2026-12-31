| Claim | Source | Version | Checked |
|---|---|---|---|
| Rules per function, per record and per field; enforced on the server; changes of rights take effect at once or the delay is handled; the rights of the person count, not those of the service in between; customers kept apart | https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md | ASVS 5.0, 8.1 to 8.4 | 2026-12-31 |
| Broken access control is the first item of the list (background) | https://top10.owasp.org/2025/ | Top 10:2025, A01 | 2026-12-31 |
| A filter with the value `undefined` is left out of the query | https://www.prisma.io/docs/orm/v7/prisma-client/special-fields-and-types/null-and-undefined | Prisma ORM 7 | 2026-12-31 |
| The owner is exempt without `force`; superusers and `bypassrls` always; no policy means no rows; `truncate` and key checks are not covered | https://www.postgresql.org/docs/current/ddl-rowsecurity.html | 19 | 2026-12-31 |
| `using`, `with check`, permissive policies joined with "or", restrictive with "and" | https://www.postgresql.org/docs/current/sql-createpolicy.html | 19 | 2026-12-31 |
| Views use the policies of their owner unless `security_invoker` is set | https://www.postgresql.org/docs/current/sql-createview.html | 19 | 2026-12-31 |
| `security_invoker` for views is new in 15 | https://www.postgresql.org/docs/release/15.0/ | 15 | 2026-12-31 |
| `security definer` functions run with the rights of their owner | https://www.postgresql.org/docs/current/sql-createfunction.html | 19 | 2026-12-31 |
| `set_config(…, true)` lasts until the end of the transaction; `current_setting(…, true)` gives null when missing | https://www.postgresql.org/docs/current/functions-admin.html | 19 | 2026-12-31 |
| `SET` does not work with transaction pooling | https://www.pgbouncer.org/features.html | current | 2026-12-31 |
| `relrowsecurity`, `relforcerowsecurity` | https://www.postgresql.org/docs/current/catalog-pg-class.html | 19 | 2026-12-31 |
| `rolsuper`, `rolbypassrls` | https://www.postgresql.org/docs/current/view-pg-roles.html | 19 | 2026-12-31 |

The SQL in the reference is written after the documentation and was not run on a server on this day. The list of copies in step 6 and the test with two customers are judgement.
