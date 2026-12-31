---
name: data-pipelines
description: Builds and repairs jobs that load, transform and publish data on a schedule, so that a second run, a late row or an empty source does not spoil the tables. Use it when you write or change an import, a warehouse model, or a dbt or Airflow project, or when a table has duplicates, gaps or old numbers although every run was green.
license: MIT
metadata:
  version: "1.0"
---

# Data pipelines

A pipeline seldom breaks loudly. It runs green and loads nothing, loads the same day twice, or misses the rows that came late.

1. **Look first:** the versions in the lock file, how one table is loaded today, who reads it. Ask for each table: what is one row, and which columns make it unique?
2. **A second run gives the same result.** Schedulers repeat failed tasks, and people rerun days. Replace a whole piece in one transaction, or merge on a key:
   ```sql
   -- wrong: a repeat doubles the day
   insert into daily_sales select … where day = '2026-11-30';
   -- right
   begin;
   delete from daily_sales where day = '2026-11-30';
   insert into daily_sales select … where day = '2026-11-30';
   commit;
   ```
3. **The run gets its period from outside.** No `now()` and no "yesterday" inside a step; a rerun next week must load the same day. Use a start and an end, with the end left out: `>= start and < end`. Name the time zone.
4. **Expect late rows.** "Everything newer than the newest row I have" loses each row that arrives after a younger one. Load the last days again as well, and choose their number from how late rows really come.
5. **Keep the raw data as it came,** with load time and source. Then a wrong rule is repaired by running again, not by asking the source for last year.
6. **Test before you publish.** Build beside the live table, check, then switch. Check at least: the key is unique and not null, the number of rows is near the usual one, the newest row is new enough. **No rows is a failure** unless the source says there were none.
7. **Plan the past when you change logic.** A changed rule touches only new rows. Say which days are recomputed, what that costs, and which tables below need it too.
8. **Watch the result, not the job.** Alarm when the table is older than agreed, also when the job never started.

In a dbt project, read `references/dbt.md` before you touch an incremental model or a snapshot. In an Airflow project, read `references/airflow.md` before you use a date or a schedule.

Try it on a copy or a development schema. Ask before you rebuild or delete a table that others read. For queues and single jobs see `background-jobs`.

Done when two runs for the same day leave the same rows, a late row arrives in its day, and an empty source turns the run red.
