| Claim | Source | Version | Checked |
|---|---|---|---|
| Support dates | https://www.php.net/supported-versions.php | 8.3 to 8.6 | 2026-12-31 |
| Every change listed for 8.6 | https://github.com/php/php-src/blob/PHP-8.6/UPGRADING | 8.6 | 2026-12-31 |
| Every change listed for 8.5 | https://github.com/php/php-src/blob/PHP-8.5/UPGRADING | 8.5 | 2026-12-31 |
| Every change listed for 8.4 | https://github.com/php/php-src/blob/PHP-8.4/UPGRADING | 8.4 | 2026-12-31 |
| `0 == "abc"` is false, more `TypeError`, PDO throws | https://www.php.net/manual/en/migration80.incompatible.php | 8.0 | 2026-12-31 |
| `strict_types` counts per file, for calls | https://www.php.net/manual/en/language.types.declarations.php | 8.6 | 2026-12-31 |
| `"10" == "1e1"` | https://www.php.net/manual/en/language.operators.comparison.php | 8.6 | 2026-12-31 |
| Placeholders stand for whole values only | https://www.php.net/manual/en/pdo.prepared-statements.php | 8.6 | 2026-12-31 |
| PDO for MySQL prepares the statement itself by default | https://www.php.net/manual/en/ref.pdo-mysql.php | 8.6 | 2026-12-31 |
| PDO throws by default since 8.0 | https://www.php.net/manual/en/pdo.error-handling.php | 8.0 | 2026-12-31 |
| `htmlspecialchars()` covers both quotes since 8.1 | https://www.php.net/manual/en/function.htmlspecialchars.php | 8.1 | 2026-12-31 |
| `password_hash()`: default, cost, length of 255 | https://www.php.net/manual/en/function.password-hash.php | 8.4 | 2026-12-31 |
| `json_decode()` gives `null` for an error | https://www.php.net/manual/en/function.json-decode.php | 8.6 | 2026-12-31 |
| `file_get_contents()` gives `false`; waits 60 seconds | https://www.php.net/manual/en/function.file-get-contents.php, https://www.php.net/manual/en/filesystem.configuration.php | 8.6 | 2026-12-31 |
| `Error` and `Exception` are both `Throwable` | https://www.php.net/manual/en/class.throwable.php | 8.6 | 2026-12-31 |
| Reference left after `foreach` | https://www.php.net/manual/en/control-structures.foreach.php | 8.6 | 2026-12-31 |
| `post_max_size`, `upload_max_filesize` | https://www.php.net/manual/en/ini.core.php | 8.6 | 2026-12-31 |
| Session lock | https://www.php.net/manual/en/function.session-write-close.php | 8.6 | 2026-12-31 |
| `composer why-not`; `platform` | https://getcomposer.org/doc/03-cli.md, https://getcomposer.org/doc/06-config.md | 2 | 2026-12-31 |

That a payment page which returns with a POST finds no session under `Lax` follows from the 8.6 notes: the cookie is not sent on cross-site requests other than top-level navigation with safe methods. The order of the upgrade steps is our own advice.
