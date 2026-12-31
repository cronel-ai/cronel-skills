# dbt

Checked with the documentation in December 2026; dbt Core was at 1.12. Look at `dbt --version`, and choose the same version on the documentation page.

## Incremental models

| What you see | Cause | What to do |
|---|---|---|
| Duplicates | No `unique_key`: most adapters then only add rows | Set it, with a `unique` test |
| Duplicates in spite of a key | A column of the key is null, and null matches nothing | Fill it, or build a key from all columns; test `not_null` |
| The merge fails, or rows multiply | The new rows contain one key twice | Remove duplicates in the model, with a clear order |
| Missing rows | `where updated_at > (select max(updated_at) from {{ this }})` skips late rows | Go back some days, and let the key replace what is there |
| A new column is not in the table | `on_schema_change` is `ignore` by default | `append_new_columns` or `fail` |
| The new column is null for old rows | No setting fills the past | Full refresh, or an update of your own |
| Old rows follow the old rule | Changed code touches only new rows | Full refresh of this model and those below it: `dbt build --full-refresh --select my_model+` |

Before a full refresh, look at the size, and ask whether the source still has the old rows. If not, it deletes history. `full_refresh: false` in the model protects such a table.

On the first run `is_incremental()` is false. Test both ways: once from empty, then again.

**Microbatch** replaces the filter: you give `event_time`, `batch_size`, `begin` and `lookback`. Batches are cut in UTC. A parent without `event_time` is read in full for each batch, without a warning.

## Snapshots

- They record the state at the time of the run. What changes twice between two runs is seen once. They cannot fill the past.
- With `strategy: timestamp`, a change that does not touch `updated_at` is missed. Use `check` with a list of columns if the source is not careful.
- Deleted rows stay "valid" by default. Set `hard_deletes: invalidate` or `new_record`.
- A snapshot cannot be rebuilt: dropping its table loses the history for good. `--full-refresh` leaves snapshots alone.

## Tests

- `dbt build` runs each model and then its tests, and skips what depends on a failure. `dbt run` followed by `dbt test` finds the fault after the bad data is published.
- The key is `data_tests:`; `tests:` still works. From 1.10.5 the arguments of a generic test go under `arguments:`.
- Tests with `severity: warn` do not stop anything. Read the output.
- Unit tests check logic with rows you make up. Run them in development and CI, not in production.
- Check the age of the sources before the run. A build on yesterday's data is green too.

## Habits

- Refer to tables with `ref()` and `source()`. A name written out breaks the order and the development schema.
- With `--defer`, models you did not build are read from production. You then compare a mix; say so.
- One staging model per source table, for names and types only. Business rules come after that, each in one place.
- Look at `target/compiled/` to see the SQL that really ran.
