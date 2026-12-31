cat > invoice.py <<'P'
import os, sys, json
TITLE = "Invioce"
def total(lines, vat = 0.2):
    sum = 0
    for l in lines:
        sum = sum + l["price"] * l["qty"]
    return round(sum + sum*vat, 1)
def render(lines) :
    out = TITLE + "\n"
    for l in lines: out += l["name"] + " " + str(l["price"]) + "\n"
    return out + "Total: " + str(total(lines))
P
git init -q && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm start
