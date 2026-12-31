# From Django 5.2 to 6.1

| Version | Support ends | Needs |
|---|---|---|
| 5.2 LTS | April 2028 | Python 3.10 or later |
| 6.0 | April 2027 | Python 3.12 or later |
| 6.1 | December 2027 | Python 3.12, PostgreSQL 15, MySQL 8.4 or MariaDB 10.11 |

Go one version at a time. On the old version first run the tests with `python -Wa manage.py test` and clear the deprecation warnings.

## To 6.0

- **Primary keys:** `DEFAULT_AUTO_FIELD` is now `BigAutoField`. A project that never set it gets new migrations that rewrite every primary key. Set the old value to keep them out:

  ```python
  DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
  ```

  Then run `makemigrations --check`.
- `forms.URLField` takes `https` for an address without a scheme.
- Mail functions want keyword arguments for everything after the first four values.
- A custom `pre_save()` of a field may run more than once. It must not count or send.
- New: `django.tasks`, a content security policy (`SECURE_CSP` with its middleware) and template partials. If the project uses another package for these, keep it until somebody decides to move.

## To 6.1

**Silent:**

- Cookies that an older version wrote with `set_signed_cookie()` are refused. To go over gently, set `SIGNED_COOKIE_LEGACY_SALT_FALLBACK = True` for a while.
- `first()` and `last()` no longer sort by primary key after an empty `order_by()`. You get any row.
- Cached pages and template fragments that vary on something get new keys, so expect many misses right after the deploy.
- Aliases in SQL are quoted now. Raw SQL that uses an alias with capital letters has to quote it too.

**Loud, or with a warning:**

- `union()` with a default ordering fails if the ordering field is not selected. Call `order_by()` after combining.
- `EMAIL_HOST` and the other `EMAIL_...` settings move into `MAILERS`, and `connection=` becomes `using=`. `fail_silently` is on its way out; catch the error instead.
- `select_related()` without names is deprecated.

**New and useful:**

- `Order.objects.fetch_mode(models.FETCH_PEERS)` loads a missing relation for all rows of the list at once, not one by one. `FETCH_RAISE` raises an error instead, good for a page that must stay fast.
- `on_delete=models.DB_CASCADE` lets the database delete. It is fast and sends no `pre_delete` or `post_delete`, so files on disk and search entries stay behind.

## Uploads and large bodies

`DATA_UPLOAD_MAX_MEMORY_SIZE` (2.5 MB) does not count files in a form. `FILE_UPLOAD_MAX_MEMORY_SIZE` only decides between memory and disk. Neither stops a huge file, so set the limit in the proxy, and check `file.size` in the form.
