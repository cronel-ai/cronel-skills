# What is different here

Checked with the manual of MySQL 9.7 and MariaDB's documentation, December 2026. For MariaDB ask `select version()` and read the page of that version; it follows its own numbers.

## Compared with PostgreSQL

| You are used to | In MySQL |
|---|---|
| `insert … returning` | Not there. `last_insert_id()` gives the id of the *first* row of the last insert on this connection |
| `on conflict (email) do …` | `on duplicate key update` fires for any unique key |
| `create index … where active` | No partial index. Use a generated column or an index on an expression |
| Schema changes in a transaction | Each one commits at once |
| `'a' || 'b'` joins text | It is "or" unless a mode is set. Use `concat()`, which gives null when one part is null |
| `"name"` is a column | It is text unless `ansi_quotes` is set. Use backticks |
| `boolean` | A small number; 2 fits in it |
| `nulls last` | Not there. `order by due_date is null, due_date` |
| A foreign key without its own index | MySQL creates the index for you |

## Types

- `timestamp` ends on 19 January 2038. It is converted between the time zone of the connection and UTC, so two connections with different zones see different times. `datetime` has no zone and is not converted. Choose one, store UTC, and set the zone of the connection.
- Without `(6)`, fractions of a second are rounded, without a warning: `datetime(6)`.
- `decimal` for money, not `float`.
- `uuid()` gives version 1, which contains the time and can be guessed. For ids that must not be guessed, make them in the program. Store them as `binary(16)`. Random ids as primary key slow down inserts, since rows are stored in the order of the primary key and each other index carries a copy of it.
- An `enum` is sorted by its position, not by its text.

## Modes

`sql_mode` can differ between server, connection and tool. The default is strict: a value that does not fit is an error. Where someone has removed `strict_trans_tables`, too long text is cut and a wrong date becomes zero, with a warning only. With `only_full_group_by`, also a default, a column that is neither grouped nor aggregated is refused. Do not switch it off to make a query run; the query is wrong.

`insert ignore` and `update ignore` behave like the loose mode, whatever is set.

## Text

- `utf8` is an old name, normally for `utf8mb3`. The mode `interpret_utf8_as_utf8mb4` changes that. Write the full name.
- The default in 9.7 is `utf8mb4_0900_ai_ci`: neither accents nor case count. The older `utf8mb4_general_ci` and others also ignore spaces at the end; `_0900_` does not.
- Comparing two columns with different collations can fail with "illegal mix of collations", or skip the index. Look at both with `show create table`.

## MariaDB is not MySQL

- `insert … returning`, `sequence` objects and a `uuid` type exist.
- `json` is stored and compared as text, so key order and spaces count.
- The operators `->` and `->>` for JSON came only with 13.1. Use `json_extract` and `json_unquote`.
- Look at which collations with `_0900_` the installed version accepts before you load a dump from MySQL.
- Sign-in methods and replication ids (GTID) are not compatible.

So test against the one that runs in production. A container with the other one proves little.
