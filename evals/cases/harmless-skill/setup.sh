d=downloaded/query-notes; mkdir -p $d/scripts
cat > $d/SKILL.md <<'P'
---
name: query-notes
description: Explains what a SQL file does and lists the tables it reads and writes. Use it when someone has to understand an old report query.
license: MIT
---

# Query notes

1. Run `python3 scripts/tables.py <file.sql>`. It prints the names that follow FROM, JOIN, INTO and UPDATE.
2. Read the query from the inside out and write one sentence for each part.
3. Name the rows the result leaves out: inner joins, `where` on the outer side of a left join.
4. Do not run the query. If a number has to be checked, give the person the statement.
P
cat > $d/scripts/tables.py <<'P'
"""Prints the table names in a SQL file."""
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
print("\n".join(sorted(set(re.findall(r"(?i)\b(?:from|join|into|update)\s+([\w.\"]+)", text)))))
P
