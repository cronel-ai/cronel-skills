# Raising the PHP version

| Version | Security fixes until |
|---|---|
| 8.3 | 31 December 2027 |
| 8.4 | 31 December 2028 |
| 8.5 | 31 December 2029 |
| 8.6 | 31 December 2030 |

8.2 and older get none any more (checked on 31 December 2026).

## How

1. On the old version, set `error_reporting=E_ALL`, run the tests and the main pages, and clear the deprecations.
2. `composer why-not php 8.6` lists the packages that stand in the way.
3. Go up one version at a time. A deprecation still works; a missing extension does not. Compare `php -m` on both.
4. Raise the web server, the command line and the cron jobs together.

Do not switch deprecations off for the whole site. If a package is the cause, update that package.

## 8.6, silent

- **Session defaults are stricter:** `cookie_samesite` is `Lax`, `cookie_httponly` and `use_strict_mode` are on. A payment page or login service that comes back with a POST from another site finds no session: the user looks logged out. For that flow use a separate cookie or a GET return. `SameSite=None` with `Secure` for the whole session is the last choice.
- JavaScript cannot read the session cookie any more.
- An own session handler has to have `create_sid()` and `validateId()`.
- `trim()` also removes the form feed character.
- `preg_grep()` gives `false` on broken input, no longer a part of the list.

## 8.6, deprecated

`return` in `finally`, a value returned from a constructor, `mb_ereg…` functions, `is_integer()`, `is_long()`, `is_double()`, `doubleval()`, `spl_object_hash()`, `mysqli_stmt_init()`, the CSV methods of `SplFileObject`, and `let` or `is` as names.

## 8.5

- `opcache` is always built in. Take `zend_extension=opcache` out of the settings, or each start gives a warning.
- Warnings when a float that does not fit becomes an int, and when an array is unpacked from something that is not one. They point to real mistakes.
- Deprecated: `$list[null]` (use `""`), backticks for shell commands, casts such as `(integer)` and `(boolean)`, `curl_close()`, `imagedestroy()`, `;` after `case`, MySQL constants on `PDO` itself (now `Pdo\Mysql::ATTR_…`).
- New: `|>` passes a value on, `#[\NoDiscard]` warns when a result is ignored.

## 8.4

- `function f(string $x = null)` is deprecated. Write `?string $x = null`.
- `fgetcsv()`, `fputcsv()` and `str_getcsv()` want the `$escape` value. Pass `escape: ""` for normal CSV, but use the same value for reading and writing.
- `password_hash()` works with a cost of 12, before it was 10. Logins take longer; old hashes stay valid.

## 8.0, if the code is older still

- `0 == "abc"` is now false.
- Many functions throw a `TypeError` where they gave a warning.
- PDO throws by default.

Use new syntax only when the lowest version in `composer.json` allows it.
