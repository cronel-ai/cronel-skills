---
name: data-analysis
description: Answers questions from tables, exports and databases with numbers that hold up, from one quick count to a full analysis in a notebook. Use it when the person asks how many, how much, which or why, or wants a CSV file, a spreadsheet export or a query result examined, compared or explained.
license: MIT
metadata:
  version: "1.0"
---

# Data analysis

A wrong number looks just like a right one. The query runs, the total appears, and nobody sees that a join counted each order twice.

## For every number, even a single one

1. **Say what is counted,** in one sentence with the answer: "Paid orders, by payment date, Berlin time, without test accounts, 1 to 30 November." If the question can mean two things that differ much, give the likelier one and name the other.
2. **Find out what one row is.** One order, or one line of an order? Compare `count(*)` with `count(distinct id)`. Look at a few rows, the oldest and newest date, and the nulls.
3. **Total first, then join.** A join to a table with several rows per order repeats the order:
   ```sql
   -- wrong: an order with 3 items counts its total 3 times
   select sum(o.total) from orders o join items i on i.order_id = o.id;
   -- right
   select sum(total) from orders o
   where exists (select 1 from items i where i.order_id = o.id);
   ```
4. **Check it a second way:** another table, a known total, or ten rows by hand. A number that is surprisingly good is wrong until shown otherwise.

Only read. Use a read-only login if there is one, put a limit on a big table, and do not send rows with personal data to outside services.

Stop here when one number was asked for. Give the number, what it counts, and the doubt that is left.

## For a comparison or a "why"

5. **Compare equal things.** The current month is not over. Leave it out or compare the same days. Give the number of cases beside each percentage.
6. **Do not average averages,** and do not add up distinct users per day to get users per month. Go back to the rows.
7. **Count what drops out.** Note the rows after each filter and join. `left join` with a `where` on the right table silently drops the rows without a match; put the condition into the `on`.
8. **Look at the groups under a total.** A total can fall while each group rises, because the mix changed.
9. **Say "goes together with", not "because".** For a cause you need an experiment, or a reason why nothing else fits.

Before you use pandas, Polars or a CSV file, read `references/tables-in-python.md`. Before you hand over a notebook, read `references/notebooks.md`.

Keep the query or script beside the answer, so that the number can be made again.

Done when a second way gives the same number, the row counts of each step are explained, and the first sentence answers the question.
