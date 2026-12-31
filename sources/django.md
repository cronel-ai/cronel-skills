| Claim | Source | Version | Checked |
|---|---|---|---|
| Support dates | https://www.djangoproject.com/download/ | 5.2, 6.0, 6.1 | 2026-12-31 |
| Python and database versions; every change listed for 6.0 | https://docs.djangoproject.com/en/6.1/releases/6.0/ | 6.0 | 2026-12-31 |
| Every change listed for 6.1; fetch modes; `DB_CASCADE` without signals; `MAILERS` | https://docs.djangoproject.com/en/6.1/releases/6.1/ | 6.1 | 2026-12-31 |
| 5.2 needs Python 3.10 | https://pypi.org/project/Django/5.2/ | 5.2 | 2026-12-31 |
| `SIGNED_COOKIE_LEGACY_SALT_FALLBACK`, `DATA_UPLOAD_MAX_MEMORY_SIZE`, `SECURE_PROXY_SSL_HEADER` | https://docs.djangoproject.com/en/6.1/ref/settings/ | 6.1 | 2026-12-31 |
| Object permissions do not cover lists and create | https://www.django-rest-framework.org/api-guide/permissions/ | 3.18 | 2026-12-31 |
| Bulk calls skip `save()` and signals; `select_for_update()` in `TestCase` | https://docs.djangoproject.com/en/6.1/ref/models/querysets/ | 6.1 | 2026-12-31 |
| `auto_now` is not changed by `update()` | https://docs.djangoproject.com/en/6.1/ref/models/fields/ | 6.1 | 2026-12-31 |
| `save()` does not call `full_clean()` | https://docs.djangoproject.com/en/6.1/ref/models/instances/ | 6.1 | 2026-12-31 |
| Errors inside `atomic`, `on_commit`, `TestCase` | https://docs.djangoproject.com/en/6.1/topics/db/transactions/ | 6.1 | 2026-12-31 |
| Tasks: no worker, default backend, JSON | https://docs.djangoproject.com/en/6.1/topics/tasks/ | 6.1 | 2026-12-31 |
| No transactions in async code; `CONN_MAX_AGE`; middleware | https://docs.djangoproject.com/en/6.1/topics/async/ | 6.1 | 2026-12-31 |
| Historical models have no own methods | https://docs.djangoproject.com/en/6.1/topics/migrations/ | 6.1 | 2026-12-31 |
| `AddIndexConcurrently` | https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/operations/ | 6.1 | 2026-12-31 |
| `sqlmigrate`, `check --deploy`, `makemigrations --check` | https://docs.djangoproject.com/en/6.1/ref/django-admin/ | 6.1 | 2026-12-31 |
| `delay_on_commit` returns no id | https://docs.celeryq.dev/en/stable/django/first-steps-with-django.html | 5.4 to 5.7 | 2026-12-31 |

The advice about signals and about async views that only read is our own judgement.
