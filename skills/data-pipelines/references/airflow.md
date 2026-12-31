# Airflow

Checked with the documentation of Airflow 3.4 (December 2026). Version 3 changed the meaning of dates, and most examples on the web are for version 2. Look at `airflow version` first.

## The date trap

In version 2, a daily run got the day *before* it as its period. In version 3, a schedule written as a cron text or `@daily` belongs to the moment it fires:

```
run at 2026-12-01 00:00     version 2            version 3, default
data_interval_start         2026-11-30 00:00     2026-12-01 00:00
data_interval_end           2026-12-01 00:00     2026-12-01 00:00
ds                          2026-11-30           2026-12-01
```

So `where ts >= data_interval_start and ts < data_interval_end` finds **nothing**, and the task is green. A filter on `ds` loads the day that has just begun.

To get a period again, choose the timetable openly:

```python
from airflow.sdk import dag, CronDataIntervalTimetable

@dag(schedule=CronDataIntervalTimetable("0 0 * * *", timezone="Europe/Berlin"),
     start_date=..., catchup=False)
```

Or set `create_cron_data_intervals = True` in the section `[scheduler]`, for the whole installation. Ask before you change that: all other schedules follow it.

Test it: print the start and end of one run, and make a run fail when they are equal.

## More that changed with 3

- `catchup` is off by default. Days missed while the DAG was paused or new are not made up. Start a backfill for them, or set `catchup=True` when each day counts.
- `execution_date`, `next_ds`, `prev_ds` and similar names are gone. Use `logical_date`, `data_interval_start` and `data_interval_end`.
- For a run started by hand, do not take the day from the interval. Use `logical_date`, or give the day as a parameter.
- Tasks cannot read Airflow's own database any more. Use the client or the task context.
- Imports moved to `airflow.sdk`; the old paths still work but will go. `ruff check dags/ --select AIR` finds much of the old usage.

## Tasks

- A task is repeated: by `retries`, by a person, by a backfill. Write each so that a second run replaces its result. Set `retries` and an `execution_timeout`.
- Tasks run on different machines. A file in `/tmp` is not there for the next one. Pass a path in shared storage.
- What a task returns is stored as an XCom in the database. Return a path or a count, not a table.
- Code at the top level of the file runs each time the file is read, many times an hour. No queries, no requests and no reading of variables there; put them into the task.
- `max_active_runs=1` when two days must not run side by side.
- `trigger_rule="all_done"` on a last step can turn a run green after a failure. The state of a run follows from its last tasks.

## Trying it

`airflow dags test my_dag 2026-12-01` runs it once in one process, without the scheduler. It does write to the real targets, so point the connections to a development database first.
