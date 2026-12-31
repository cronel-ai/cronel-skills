# Tables in Python

Checked with pandas 3.1, Polars 2.2 and DuckDB 2.0 (December 2026). Print the installed version first; pandas 3 changed much.

## Reading a file

A CSV has no types. The reader guesses, and guesses wrong silently:

- `00123` becomes 123. Read postal codes, phone numbers and ids as text: `dtype={"zip": "str"}`.
- `NA`, `null` and `None` in the text become missing values. Namibia has the code `NA`. Use `keep_default_na=False` for such columns.
- `03/04/2026` is March or April. Give the format: `pd.to_datetime(s, format="%d/%m/%Y")`.
- `1.234,56` needs `decimal=","` and `thousands="."`.
- A spreadsheet that opened the file before you may have changed ids and dates already. Ask for the first export.

Then compare the number of rows with the source.

## Joining

```python
m = orders.merge(customers, on="customer_id", how="left",
                 validate="many_to_one", indicator=True)
assert len(m) == len(orders)
print(m["_merge"].value_counts())
```

`validate` stops when a customer is there twice. `indicator` shows who had no match.

**pandas joins missing keys with each other.** Ten orders without a customer and three customers without an id give thirty rows. SQL does not, and Polars does not by default. Remove missing keys before the join.

## Grouping

`groupby` leaves out rows whose key is missing. The groups then add up to less than the total. Use `dropna=False`, or say how many are missing.

`mean` skips missing values. Decide whether "no answer" is a zero or no value at all.

## pandas 3

| Old habit | Now |
|---|---|
| `df[df.a > 1]["b"] = 0` | Never changes `df`. Write `df.loc[df.a > 1, "b"] = 0` |
| `df[col].fillna(0, inplace=True)` | Does not change `df` either. `df[col] = df[col].fillna(0)` |
| `dtype == object` finds text | Text columns are `str` |
| `astype("int64")` of a date gives nanoseconds | Usually microseconds now, 1,000 times smaller. Use `.dt.as_unit("ns")` first |
| Grouping by a category shows empty groups | Only groups that occur; `observed=False` for all |

Many answers on the web and in your memory are for pandas 1 and 2.

## Dates

- Set the time zone before you cut to days. In UTC, an evening order in New York belongs to the next day.
- `between '2026-11-01' and '2026-11-30'` on a timestamp loses nearly the whole last day. Use `>= '2026-11-01' and < '2026-12-01'`.
- A day without orders has no row. Fill the calendar before you compute an average per day.

## Which tool

A question in SQL about files, also large ones, is quickest with DuckDB: `select count(*) from 'orders/*.parquet'`. Use what the project has. Do not install a second table library for one question.

## Money

Sum cents as whole numbers or as decimals. Floats differ in the last digits, and `==` between two totals fails. Never add amounts in different currencies.
