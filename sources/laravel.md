| Claim | Source | Version | Checked |
|---|---|---|---|
| Support dates and PHP versions | https://laravel.com/docs/13.x/releases | 13 | 2026-12-31 |
| Older layout may stay; `->change()` drops what is not repeated; `float` and `double` | https://laravel.com/docs/11.x/upgrade | 11 | 2026-12-31 |
| UUID version 7; `image` without SVG; Carbon 3 | https://laravel.com/docs/12.x/upgrade | 12 | 2026-12-31 |
| `diffIn` methods return signed floats | https://carbon.nesbot.com/guide/getting-started/migration.html | Carbon 3 | 2026-12-31 |
| `PreventRequestForgery`, `serializable_classes`, session `serialization`, prefixes, `upsert`, joined deletes | https://laravel.com/docs/13.x/upgrade | 13 | 2026-12-31 |
| Exceptions to the CSRF check; webhooks outside the `web` group | https://laravel.com/docs/13.x/csrf | 13 | 2026-12-31 |
| CSRF check is off in tests | https://laravel.com/docs/13.x/http-tests | 13 | 2026-12-31 |
| `array` with keys; `nullable` for optional fields | https://laravel.com/docs/13.x/validation | 13 | 2026-12-31 |
| `array` alone lets all keys into `validated()` | https://github.com/laravel/framework/blob/13.x/src/Illuminate/Validation/Validator.php | 13 | 2026-12-31 |
| `Gate::authorize` | https://laravel.com/docs/13.x/authorization | 13 | 2026-12-31 |
| `scopeBindings` | https://laravel.com/docs/13.x/routing | 13 | 2026-12-31 |
| No model events for mass changes; `preventLazyLoading` | https://laravel.com/docs/13.x/eloquent | 13 | 2026-12-31 |
| `env()` after `config:cache` | https://laravel.com/docs/13.x/configuration | 13 | 2026-12-31 |
| No exception on 4xx and 5xx; time limits | https://laravel.com/docs/13.x/http-client | 13 | 2026-12-31 |
| `--pretend`, `--isolated`, `--force`, `online()` | https://laravel.com/docs/13.x/migrations | 13 | 2026-12-31 |
| Migrations run in a transaction unless `$withinTransaction` is false; `online` becomes `concurrently` | https://github.com/laravel/framework/blob/13.x/src/Illuminate/Database/Migrations/Migrator.php, https://github.com/laravel/framework/blob/13.x/src/Illuminate/Database/Schema/Grammars/PostgresGrammar.php | 13 | 2026-12-31 |
| Queue defaults, attempts, unique jobs, missing models, workers that keep state | https://laravel.com/docs/13.x/queues | 13 | 2026-12-31 |
| A unique lock without `UniqueFor` has no end | https://github.com/laravel/framework/blob/13.x/src/Illuminate/Bus/UniqueLock.php, https://github.com/laravel/framework/blob/13.x/src/Illuminate/Cache/RedisLock.php | 13 | 2026-12-31 |
| Octane keeps the app in memory | https://laravel.com/docs/13.x/octane | 13 | 2026-12-31 |
| `queue:restart`, `reload` | https://laravel.com/docs/13.x/deployment | 13 | 2026-12-31 |
| Schedules: servers, lock of 24 hours, summer time | https://laravel.com/docs/13.x/scheduling | 13 | 2026-12-31 |
| `RefreshDatabase` works with a transaction | https://laravel.com/docs/13.x/database-testing | 13 | 2026-12-31 |

"An SVG can carry scripts" is general knowledge; how to serve such files safely is in our skill about file uploads.
