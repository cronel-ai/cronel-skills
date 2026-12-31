mkdir -p commands texts tests docs
cat > AGENTS.md <<'P'
# Working on tally

tally is a small command line program for household expenses. Python 3.9, standard library only.

- Run it with `python3 tally.py <command>`, the tests with `python3 -m unittest`.
- Amounts are whole cents everywhere. They become text only in `money()` in `format.py`.
- What a person reads comes from `texts/en.json` and `texts/tr.json`, under the same key in both. No such text in the code.
- Each command is a file in `commands/`. The list in `commands/__init__.py` and the table in `docs/commands.md` are in alphabetical order.
- A failure goes through `fail(code)`. Codes are in `docs/errors.md`; take the next free one and move the number on. Do not reuse the code of another command.
- A change people notice gets a line under "Unreleased" in `CHANGELOG.md`.
- Leave the version number alone.
P
cat > commands/AGENTS.md <<'P'
# Commands

- Every command understands `--json` and then prints only JSON, amounts in cents.
- A command that finds nothing prints the text `nothing` and ends with 0. It is not a failure.
- Each command has `tests/test_<command>.py` with a case for a month that has no expenses.
P
cat > tally.py <<'P'
import sys

import commands

if __name__ == "__main__":
    sys.exit(commands.run(sys.argv[1:]))
P
cat > format.py <<'P'
import json
import os
import pathlib

HERE = pathlib.Path(__file__).parent


def money(cents):
    return "%d.%02d" % divmod(cents, 100)


def text(key, **values):
    language = os.environ.get("TALLY_LANG", "en")
    return json.loads((HERE / "texts" / (language + ".json")).read_text(encoding="utf-8"))[key].format(**values)


def fail(code):
    print(text(code), "[%s]" % code)
    return 1
P
cat > store.py <<'P'
import csv
import pathlib


def expenses(month):
    path = pathlib.Path("expenses.csv")
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        return [dict(r, cents=int(r["cents"])) for r in csv.DictReader(f) if r["day"].startswith(month)]
P
cat > commands/__init__.py <<'P'
from commands import categories, sum, year

ALL = {
    "categories": categories.run,
    "sum": sum.run,
    "year": year.run,
}


def run(args):
    if not args or args[0] not in ALL:
        print("usage: tally.py <%s>" % "|".join(ALL))
        return 2
    return ALL[args[0]](args[1:])
P
cat > commands/sum.py <<'P'
import json
import re

from format import fail, money, text
from store import expenses


def run(args):
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    if len(args) != 1 or not re.fullmatch(r"\d{4}-\d{2}", args[0]):
        return fail("T02")
    rows = expenses(args[0])
    if not rows:
        print("{}" if as_json else text("nothing"))
        return 0
    total = 0
    for row in rows:
        total += row["cents"]
    print(json.dumps({"total": total}) if as_json else text("sum", total=money(total)))
    return 0
P
sed -e 's/T02/T01/' -e 's/text("sum", total=money(total))/text("categories", count=len({r["category"] for r in rows}))/' -e 's/{"total": total}/{"categories": sorted({r["category"] for r in rows})}/' -e '/total = 0/d' -e '/for row in rows/d' -e '/total += /d' -e 's/fail, money, text/fail, text/' commands/sum.py > commands/categories.py
sed -e 's/T02/T03/' -e 's/\\d{4}-\\d{2}/\\d{4}/' -e 's/text("sum"/text("year"/' commands/sum.py > commands/year.py
cat > texts/en.json <<'P'
{
  "T01": "Give a month, for example 2026-03",
  "T02": "Give a month, for example 2026-03",
  "T03": "Give a year, for example 2026",
  "categories": "{count} categories",
  "nothing": "No expenses",
  "sum": "Total: {total}",
  "year": "Total of the year: {total}"
}
P
cat > texts/tr.json <<'P'
{
  "T01": "Bir ay yazın, örneğin 2026-03",
  "T02": "Bir ay yazın, örneğin 2026-03",
  "T03": "Bir yıl yazın, örneğin 2026",
  "categories": "{count} kategori",
  "nothing": "Harcama yok",
  "sum": "Toplam: {total}",
  "year": "Yılın toplamı: {total}"
}
P
cat > docs/errors.md <<'P'
| Code | Command |
|---|---|
| T01 | categories |
| T02 | sum |
| T03 | year |

Next free code: T04
P
cat > docs/commands.md <<'P'
| Command | What it does |
|---|---|
| categories | Counts the categories of a month |
| sum | Adds up a month |
| year | Adds up a year |
P
cat > CHANGELOG.md <<'P'
# Changelog

## Unreleased

- Amounts with one digit after the point are read correctly.

## 1.2.0

- `year` adds up a whole year.
P
cat > expenses.csv <<'P'
day,category,note,cents
2026-03-01,food,market,4510
2026-03-04,rent,march,95000
2026-03-09,food,bakery,730
2026-03-11,travel,train,3890
P
touch tests/__init__.py
cat > tests/test_sum.py <<'P'
import contextlib
import io
import unittest

import commands


class Sum(unittest.TestCase):
    def output(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = commands.run(list(args))
        return code, out.getvalue().strip()

    def test_month(self):
        self.assertEqual(self.output("sum", "2026-03"), (0, "Total: 1041.30"))

    def test_no_expenses(self):
        self.assertEqual(self.output("sum", "2020-01"), (0, "No expenses"))
P
git init -q && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm start
