# Raising Rails and Ruby

Newest: Rails 8.1.4.1 (Ruby 3.2 or later). Security fixes: 8.0 until 31 January 2027, 8.1 until 10 October 2027. 7.2 and older get none. Rails 8.2 is not released; do not write for it.

## How

1. Clear the deprecation warnings on the old version.
2. One minor version at a time: change the gem, run the tests, then `bin/rails app:update` and read its diff.
3. Leave `config.load_defaults` as it is at first. Switch the new defaults on one by one in the file `new_framework_defaults_…rb`, and raise `load_defaults` last.
4. Raise Ruby in a separate step.

## Rails 8.1

**Silent:**

- The global job setting for "after commit" does nothing any more; see `references/jobs.md`.
- **From 8.1.0 to 8.1.3, columns in `schema.rb` were sorted by name.** 8.1.4 took that back. A large diff in that file comes from there. A database made from the sorted file has another column order, which matters for `SELECT *` exports and raw inserts without names.
- **Before 8.1.4, `update_all` and `delete_all` ignored `group` and `having`** and changed every row of the table. Collect the ids first.
- `;` no longer separates values in a query string: `?a=1;b=2` is one value.
- With the defaults of 8.1, `render json:` does not escape `<` and `&`. That is right for an API. If the text ends up inside a `<script>` tag, use `json_escape`.

**Loud or with a warning:** `first` without an order on a table without a primary key, `Benchmark.ms`, the `:azure` storage service, one route with several paths. `raise_on_open_redirects` becomes `action_on_open_redirect`.

## Rails 8.0

- **`db:migrate` on an empty database loads the schema file** and does not run the old migrations. Data that a migration used to insert is missing. Put it into `db/seeds.rb`. The old way is `db:migrate:reset`, which deletes the database first.
- With the defaults of 8.0, a regular expression that runs longer than one second raises `Regexp::TimeoutError`.
- `params.expect` answers a wrong shape with 400, where `require` and `permit` often gave a 500.
- `enum status: { … }` with keyword arguments is gone: `enum :status, { … }`.

## Ruby 4.0

- **`Net::HTTP` sends no `Content-Type` by itself** when a request has a body. Before, it was `application/x-www-form-urlencoded`. Set the header, or the other server may ignore the body.
- `open("| cmd")` and the same in `IO` methods no longer start a program. Use `Open3`.
- `cgi` is gone except for its escape functions, and `SortedSet` needs its gem.
- A line that starts with `&&` or `||` goes on from the line above.

## Ruby 4.1

- `sort`, `min` and `max` use another method. Items that compare as equal can come in another order. Add a second field to the sort where the order matters.
- `require "net/http"` no longer loads `resolv`.
- Settings such as `RUBY_GC_HEAP_INIT_SLOTS` have new names, and the old ones are ignored.

Before you choose the newest Ruby, look whether every gem with native code has a build for it.
