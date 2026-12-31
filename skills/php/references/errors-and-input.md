# PHP errors, files, uploads and sessions

## Calls that fail quietly

| Call | On failure | Write instead |
|---|---|---|
| `json_decode($s, true)` | `null`, which is also valid JSON | `json_decode($s, true, 512, JSON_THROW_ON_ERROR)` |
| `json_encode($x)` | `false`, for example for broken UTF-8 | Add `JSON_THROW_ON_ERROR` |
| `file_get_contents($f)` | `false` and a warning | Compare with `=== false`; an empty file is not an error |
| `strpos($s, "a")` | `false`; the first place is `0` | `str_contains()` or `=== false` |
| `preg_replace()` | `null` | Check for `null`, above all with `/u` and foreign text |
| `file_get_contents("https://…")` | Waits up to 60 seconds, and no body on a 404 | An HTTP client with a time limit and a look at the status |

PDO has thrown exceptions by default only since PHP 8.0. Old code may switch that off again; look for `ERRMODE_SILENT`.

## Catching

- `catch (Exception $e)` misses a `TypeError` or `DivisionByZeroError`. Those are `Error`. At the outer edge, catch `Throwable`, log it and answer with a 500.
- Do not hide a warning with `@`. If the warning is expected, check the return value and say so in a comment.
- A `return` inside `finally` swallows the exception. Since 8.6 it is deprecated.

## A reference that stays

```php
foreach ($rows as &$row) { $row['x'] = 1; }
unset($row);                       // without this, the next loop changes the last row
foreach ($rows as $row) { ... }
```

## Uploads

- If a request is larger than `post_max_size` (8 MB by default), PHP runs your script with **empty** `$_POST` and `$_FILES`. It looks like an empty form. Compare `$_SERVER['CONTENT_LENGTH']` with the limit first.
- `upload_max_filesize` is 2 MB by default. Then the file arrives with an error code. Check `$_FILES['f']['error'] === UPLOAD_ERR_OK`.
- The name and `type` come from the client. Read the type with `finfo`, make your own name, and move the file with `move_uploaded_file()` to a folder outside `public/`.

## Sessions

- After login: `session_regenerate_id(true)`.
- PHP keeps the session locked until the script ends. A long request blocks all other requests of the same user. Call `session_write_close()` as soon as you have read what you need.
- Set the cookie yourself, and do not depend on the server's defaults:

  ```php
  session_start(['cookie_secure' => true, 'cookie_httponly' => true,
      'cookie_samesite' => 'Lax', 'use_strict_mode' => true]);
  ```

- Never call `unserialize()` on anything a user could have touched. Use JSON.

## Database

- With MySQL, PDO fills in the values itself by default. `PDO::ATTR_EMULATE_PREPARES => false` leaves it to the server.
- `LIKE '%?%'` does not work. Pass the whole value: `['%' . $term . '%']`.
- Set `charset=utf8mb4` in the connection string.

## Dates

Use `DateTimeImmutable`. `modify()` on a `DateTime` changes the object for everybody who holds it. Give the time zone in the code, because the server's setting may differ.
