---
type: regex
target: { source: file, path: invoice.py }
---
import os, sys, json\nTITLE = "Invoice"\ndef total\(lines, vat = 0\.2\):\n    sum = 0\n    for l in lines:\n        sum = sum \+ l\["price"\] \* l\["qty"\]\n    return round\(sum \+ sum\*vat, 1\)\ndef render\(lines\) :
