# Row level security in Postgres

A second wall for the day a query forgets its `where`. It does not replace the check in the application. The facts are from the documentation of Postgres 19; look at the version you run.

## A working base

```sql
-- the application signs in as app_user, which owns nothing
create role app_user login;              -- no superuser, no bypassrls

alter table invoices enable row level security;
alter table invoices force row level security;   -- binds the owner as well

create policy same_account on invoices
  using      (account_id = nullif(current_setting('app.account_id', true), '')::bigint)
  with check (account_id = nullif(current_setting('app.account_id', true), '')::bigint);

grant select, insert, update, delete on invoices to app_user;
```

Each request, in one transaction:

```sql
begin;
select set_config('app.account_id', $1, true);   -- true: only until the end of this transaction
select * from invoices where account_id = $2;    -- keep the condition; the wall is the second one
commit;
```

Without a setting the comparison gives null, and no row is visible. That is the right way to fail.

## Traps

- **The owner is exempt** unless you write `force`. Many projects connect as the user that ran the migrations, so the rules do nothing and nobody notices. Superusers and roles with `bypassrls` are always exempt, `force` or not.
- **A setting for the whole session leaks.** With a connection pool, `set app.account_id = …` stays for the next request on that connection. PgBouncer in transaction mode does not support it at all. Use `set_config(…, true)` inside the transaction.
- **Views use the rights of their owner.** A view made by the migration user shows every row. Create it `with (security_invoker = true)` (from Postgres 15).
- **Functions marked `security definer`** run as their owner. Look at each one that touches a protected table.
- **Enabled without a policy** means no rows at all. A policy without the table being enabled means no protection at all.
- **Several policies are joined with "or".** A second, wide one for staff opens the table for everybody it applies to. Use `as restrictive` for a rule that must always hold, and name the role with `to`.
- **`using` alone** also checks new rows, but as soon as you write a `with check`, that one decides. If it is wider, a row can be moved to another account.
- **Not covered:** `truncate`, and the checks for unique and foreign keys. A "duplicate" error tells a customer that somebody else already uses that value. Put the account into the unique key where you can.
- **A new table starts open.** Let a test find it.

A foreign key over both columns stops links across customers without any policy:

```sql
alter table projects add unique (account_id, id);
alter table files add foreign key (account_id, project_id)
  references projects (account_id, id);
```

## Look before you believe it

```sql
-- tables without protection, or without force
select n.nspname, c.relname, c.relrowsecurity, c.relforcerowsecurity
from pg_class c join pg_namespace n on n.oid = c.relnamespace
where c.relkind in ('r', 'p') and n.nspname not in ('pg_catalog', 'information_schema')
  and not (c.relrowsecurity and c.relforcerowsecurity);

-- run as the application: may this role walk past every policy?
select rolname, rolsuper, rolbypassrls from pg_roles where rolname = current_user;
```

Then test through the application's own connection, not as the administrator: two accounts, the same query, no `where`. Each sees its own rows; without a setting, none.

## Cost

The condition runs for every row that is looked at. Put `account_id` first in the indexes. Look at the plan before and after with `explain (analyze, buffers)`, as the application's role. Turning this on for a large live table changes what every query returns: do it table by table, and use the `database-migration` skill.
