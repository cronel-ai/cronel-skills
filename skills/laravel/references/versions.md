# What changed between Laravel 10 and 13

Security fixes: 11 ended on 12 March 2026, 12 ends on 24 February 2027, 13 on 17 March 2028. Laravel 13 needs PHP 8.3 or later. Go one major version at a time with that version's upgrade guide, and run the tests after each.

## Moving to 11

- **The layout may stay.** New apps have no `Http/Kernel.php` and no `Console/Kernel.php`: middleware and exceptions are set in `bootstrap/app.php`, schedules in `routes/console.php`. The guide advises against moving an old app to the new layout.
- **`->change()` forgets.** Since 11, everything you do not repeat is dropped from the column:

  ```php
  // the column was: integer, unsigned, default 1
  $table->integer('votes')->nullable()->change();                          // loses unsigned and the default
  $table->integer('votes')->unsigned()->default(1)->nullable()->change();  // keeps them
  ```

  This also hits old migrations when they run again on an empty database. Compare the finished schema before and after the upgrade.
- `float` and `double` columns no longer take total and places. For money use `decimal` or whole cents.

## Moving to 12

- `HasUuids` makes UUIDs of version 7. If something depends on the older kind, use `HasVersion4Uuids`.
- The `image` rule refuses SVG. Allow it (`image:allow_svg`) only if the files are cleaned or never shown from your own domain, because an SVG can carry scripts.
- Carbon 3 is required. Look at every `diffIn...()`: the result can be negative and have decimals.

## Moving to 13

- **CSRF:** `VerifyCsrfToken` is now `PreventRequestForgery` and first checks where the browser says the request came from. Exceptions are set in `bootstrap/app.php`:

  ```php
  $middleware->preventRequestForgery(except: ['webhooks/*']);
  ```

  Better still, keep webhooks out of the `web` group.
- **Cached objects:** new `config/cache.php` files set `serializable_classes` to `false`. If you copy that file, list each class the app caches or cache arrays instead.
- **Sessions:** new apps store sessions as JSON. Changing `serialization` in a running app logs everybody out.
- **Key names:** if the config does not set them, the default cache prefix and session cookie name change. Set `CACHE_PREFIX`, `REDIS_PREFIX` and `SESSION_COOKIE` to the old values first, or the cache is empty and users are logged out.
- **`upsert`** with an empty `uniqueBy` throws.
- **Deletes with a join** now really use `ORDER BY` and `LIMIT`. MySQL may refuse such a query. Before, the limit could be ignored and more rows were deleted than meant.

## Large tables

- An index normally blocks writes while it is built. On PostgreSQL and SQL Server add `->online()`. PostgreSQL refuses it inside a transaction, so give that migration `public $withinTransaction = false;` and nothing else to do.
- `migrate --isolated` on several servers: a server that did not get the lock exits with success although nothing has run yet. Do not start the new code because of that exit code.
- `migrate` in production asks for a yes; `--force` skips the question. Look at `--pretend` before you use it.
