| Claim | Source | Version | Checked |
|---|---|---|---|
| `between` includes both ends | https://www.postgresql.org/docs/current/functions-comparison.html | 19 | 2026-12-31 |
| pandas joins missing keys with each other; `validate`, `indicator` | https://pandas.pydata.org/docs/reference/api/pandas.merge.html | 3.1 | 2026-12-31 |
| Polars does not join missing keys by default | https://docs.pola.rs/api/python/stable/reference/dataframe/api/polars.DataFrame.join.html | 2.2 | 2026-12-31 |
| `groupby` leaves out missing keys; `observed` | https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html | 3.1 | 2026-12-31 |
| Texts read as missing, `dtype`, `decimal`, `thousands` | https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html | 3.1 | 2026-12-31 |
| pandas 3: chained writes never work, text type `str`, dates in microseconds, only groups that occur | https://pandas.pydata.org/docs/whatsnew/v3.0.0.html, https://pandas.pydata.org/docs/user_guide/copy_on_write.html | 3.0 | 2026-12-31 |
| DuckDB reads files by name in `from` | https://duckdb.org/docs/current/data/csv/overview.html | 2.0 | 2026-12-31 |
| Running a notebook from the start, stop at the first error, clearing outputs | https://nbconvert.readthedocs.io/en/latest/usage.html, https://nbconvert.readthedocs.io/en/latest/execute_api.html | latest | 2026-12-31 |

The rules about joins, periods, averages and causes follow from how SQL and arithmetic work. The advice on reports is our judgement. The Python examples were not run: the libraries were not installed on the machine.
