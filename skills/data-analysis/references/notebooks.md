# Notebooks and reports

## Run it from the top

Cells can run in any order, and a deleted cell leaves its variable behind. The result then depends on something nobody can see. Before you hand it over, run it from an empty start:

```
jupyter nbconvert --to notebook --execute analysis.ipynb --output checked.ipynb
```

It stops at the first error. Compare the numbers with the ones in your text.

- Put all inputs into the first cell: files, dates, filters, the version of the data.
- Load once, never write over the raw data, and give each step a new name.
- Move code that is used twice into a file with a test.
- Fix the seed when you draw a sample, and say so.
- Outputs are saved in the file. Before a commit, look for customer data, passwords in connection strings and huge tables. Clear them with `jupyter nbconvert --clear-output --inplace analysis.ipynb`.

Editing `.ipynb` by hand breaks it easily: it is JSON. Use the notebook tool you have, or a script, and open the result.

## Order of the report

1. The answer in one or two sentences, with the number and the period.
2. The chart or the small table that shows it: lines for time, sorted bars for groups, the axis of bars from zero.
3. What was counted and what was left out, with row counts.
4. How sure it is: number of cases, missing data, what would change the answer.
5. What to do with it, if that was asked.

The way you got there goes to the end or stays in the notebook.

## How sure is it

- Give a range, not only a value, when cases are few. Write "3 of 10", not "30%".
- Look long enough through twenty groups, and one will stand out by chance. Say how many you looked at.
- An outlier is a finding, not dirt. Look at the row before you remove it, and show the result with and without.
- Missing data is seldom random. Ask who is missing: people who cancelled, a broken tracker on one day, a new country.
- For an experiment, decide on the measure, the size and the end before it starts. Looking each day and stopping at the first good result finds effects that are not there.

## When the person expected another number

Do not bend yours. Set both side by side and find the difference: other period, other time zone, other filter, returns counted or not. Usually both are right about something different.
