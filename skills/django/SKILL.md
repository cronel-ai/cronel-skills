---
name: django
description: Writes and upgrades Django code for the installed version, with few queries, records that only their owner can open, tasks that start after the commit and migrations read as SQL. Use it when you add or change a Django model, view, API endpoint, migration or background task, or when you move a project to a newer Django.
license: MIT
metadata:
  version: "1.0"
---

# Django

Django does most things for you, except in the cases below, where it says nothing. Follow the project's own layout first.

1. **Look at the version** of Django, Python and the database in the lock file and settings. Newest is 6.1; 5.2 is the long-term version until April 2028. **Before an upgrade, or before you use tasks, mail or fetch modes, read `references/versions.md`.**
2. **Look up a record together with its owner.**
   ```python
   Invoice.objects.get(pk=pk)                             # wrong: anybody's invoice
   get_object_or_404(Invoice, pk=pk, owner=request.user)
   ```
   In Django REST framework, object permissions are not checked for lists or for create. Filter in `get_queryset()`, and check in `perform_create()`.
3. **Count the queries.** A loop that touches `order.customer` asks once per row. Use `select_related()` for one, `prefetch_related()` for many, and hold it with `assertNumQueries` in a test.
4. **`save()` does not validate.** Only forms and serializers do, or `full_clean()`. A rule that must always hold is a database constraint.
5. **Bulk calls are silent.** `update()`, `bulk_create()` and `bulk_update()` call neither `save()` nor signals, so search indexes and logs stay old. `update()` also leaves `auto_now` fields as they are.
6. **Let the database count.** `item.stock -= 1; item.save()` loses changes when two requests meet. Use `filter(pk=pk, stock__gt=0).update(stock=F("stock") - 1)` and look at the number it returns, or `select_for_update()` inside `atomic()`.
7. **Mail, tasks and calls to others start after the commit,** with `transaction.on_commit(...)`. **Before you write `atomic`, a signal, a task or an async view, read `references/transactions-and-tasks.md`.**
8. **Read a migration before you keep it:** `python manage.py sqlmigrate app 0007`. In a data migration use `apps.get_model()`, not an import; the old model has none of your methods. An index on a large PostgreSQL table needs `AddIndexConcurrently` and `atomic = False`.
9. **Before it goes live,** run `python manage.py check --deploy` with the production settings. Behind a proxy that ends HTTPS, Django believes every request is `http` until `SECURE_PROXY_SSL_HEADER` is set. Set it only if the proxy always overwrites that header.

Done when the tests pass, `python manage.py makemigrations --check` finds nothing, and each new view has a test with another user's record.
