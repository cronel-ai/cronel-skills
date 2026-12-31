---
name: php
description: Writes and updates PHP code without a framework, with strict comparisons, safe queries, errors that are seen and sessions that hold after a new PHP version. Use it when you change a PHP script, library or older site, when warnings or logouts appear after a PHP update, or before you raise the PHP version.
license: MIT
metadata:
  version: "1.0"
---

# PHP

Old PHP habits still run and still look right. The danger is in functions that return `false` or `null` where other languages stop.

1. **Find the PHP version that really serves the site:** `composer.json` (`require`, `config.platform`), the image or the host's panel. `php -v` in the shell can be another one than the web server's. **Before you raise the version, or fix deprecation notices, read `references/versions.md`.**
2. **Keep the style of the file.** In new files write `declare(strict_types=1);` and types. The line counts for calls made in that file only. Adding it to an old file changes how it runs, so test it.
3. **Compare with `===`.** `"10" == "1e1"` is true. Use `in_array($x, $list, true)`, and `hash_equals()` for tokens.
4. **Values never go into SQL text.**
   ```php
   $db->query("SELECT * FROM users WHERE email = '$email'");         // wrong
   $stmt = $db->prepare('SELECT * FROM users WHERE email = ?');
   $stmt->execute([$email]);
   ```
   A table or column name cannot be a placeholder: choose it from a fixed list.
5. **Escape at the moment of printing:** `htmlspecialchars($name)` in HTML, `rawurlencode()` in an address. Do not clean data on the way in and call it safe.
6. **Look at the return value,** or make it throw. **Before you parse JSON, read files, take uploads or use sessions, read `references/errors-and-input.md`.**
7. **Passwords:** `password_hash($p, PASSWORD_DEFAULT)` in a column of 255 characters, `password_verify()`, and `password_needs_rehash()` after login. Tokens come from `random_bytes()`.
8. **Errors go into the log, not on the page:** `display_errors=0` and `log_errors=1` in production, `error_reporting=E_ALL` everywhere.
9. **Only `public/` is reachable from the web.** Settings, `vendor/`, `.env` and uploads live outside.
10. **`composer install` on servers, `composer update` only to change versions.** Commit `composer.lock`.

Done when `php -l` passes for each changed file, the tests run on the PHP version of the server, and the log has no new warning.
