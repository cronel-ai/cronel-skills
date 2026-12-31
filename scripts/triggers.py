#!/usr/bin/env python3
"""Asks a model which skill fits each request in evals/triggers, from the names and descriptions.

  python3 scripts/triggers.py [--names-only] [--model claude-sonnet-5-6] [--jobs 4]

It shows descriptions that promise too much or too little, and pairs that get in each other's way.
A real agent also decides whether it needs a skill at all, so it opens fewer. Needs Claude Code.
"""
import argparse, concurrent.futures, json, pathlib, random, re, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
a = argparse.ArgumentParser()
a.add_argument("--model", default="claude-sonnet-5-6")
a.add_argument("--jobs", type=int, default=4)
a.add_argument("--names-only", action="store_true", help="leave the descriptions out, as Codex does since 0.176")
a.add_argument("--size", type=int, default=45)
o = a.parse_args()

about = []
for f in sorted((ROOT / "skills").glob("*/SKILL.md")):
    d = re.search(r"^description: (.*)$", f.read_text(), re.M).group(1)
    about.append("- " + f.parent.name + ("" if o.names_only else ": " + (json.loads(d) if d.startswith('"') else d)))
asked = []
for f in sorted((ROOT / "evals/triggers").glob("*.json")):
    t = json.loads(f.read_text())
    asked += [(f.stem, True, x) for x in t["opens"]] + [(f.stem, False, x) for x in t["stays_closed"]]
random.Random(1).shuffle(asked)


def ask(part):
    text = "These skills are installed:\n\n%s\n\nBelow are requests to a coding agent, one per line. For each, name the skills it should open first: none, one, or at most two, the best first. Answer only with a JSON object from the number to a list of names.\n\n%s" % (
        "\n".join(about), "\n".join("%d. %s" % (i, x[2]) for i, x in enumerate(part)))
    with tempfile.TemporaryDirectory() as t:
        r = subprocess.run(["claude", "-p", "--model", o.model, "--tools", "", "--strict-mcp-config", "--setting-sources", ""], input=text, text=True, capture_output=True, cwd=t, timeout=300)
    m = re.search(r"\{.*\}", r.stdout, re.S)
    if not m:
        raise SystemExit("no answer: " + (r.stderr or r.stdout)[:300])
    return [(x, json.loads(m.group(0)).get(str(i), [])) for i, x in enumerate(part)]


parts = [asked[i:i + o.size] for i in range(0, len(asked), o.size)]
with concurrent.futures.ThreadPoolExecutor(o.jobs) as pool:
    got = [y for part in pool.map(ask, parts) for y in part]
good = 0
for (name, opens, text), names in sorted(got, key=lambda x: x[0]):
    ok = (name in names) == opens
    good += ok
    if not ok:
        print("%-28s %s %s\n    chosen: %s" % (name, "should open:" if opens else "should stay closed:", text, ", ".join(names) or "none"))
print("%d of %d requests right, %s" % (good, len(got), o.model))
