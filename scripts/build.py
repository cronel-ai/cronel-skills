#!/usr/bin/env python3
"""Writes the list in README.md and the bundles for Claude Code from pools.json and skills/.

  python3 scripts/build.py            write
  python3 scripts/build.py --check    fail when something is not up to date
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = "cronel-ai/cronel-skills"
MARKET = "cronel-skills"
CHECK = "--check" in sys.argv[1:]
stale = []


def put(path, text):
    p = ROOT / path
    if p.exists() and p.read_text() == text:
        return
    stale.append(path)
    if not CHECK:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)


def as_json(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def about(name):
    text = (ROOT / "skills" / name / "SKILL.md").read_text()
    d = re.search(r"^description: (.*)$", text, re.M).group(1).strip()
    d = json.loads(d) if d.startswith('"') else d
    return re.split(r"\. Use it (?:once )?(?:when|to|for|before|after|at)\b", d)[0].rstrip(".") + "."


def main():
    pools = json.loads((ROOT / "pools.json").read_text())["pools"]
    f = ROOT / "evals" / "results.json"
    measured = {}
    for line in json.loads(f.read_text())["cases"] if f.exists() else []:
        measured.setdefault(line["skill"], []).append(line)
    total = sum(len(p["skills"]) for p in pools)
    owner = {"name": "Cronel", "url": "https://github.com/" + REPO}

    rows = []
    for p in pools:
        rows.append("### %s\n\n%s\n\n| Skill | What it does | Measured |\n|---|---|---|" % (p["title"], p["about"]))
        for s in p["skills"]:
            m = measured.get(s, [])
            m = [x for x in m if x["named"]] or m
            note = "%d%% → %d%%" % tuple(round(100 * sum(x[k] for x in m) / len(m)) for k in ("without", "with")) if m else "not yet"
            rows.append("| [`%s`](skills/%s/SKILL.md) | %s | %s |" % (s, s, about(s), note))
        rows.append("")
    readme = (ROOT / "README.md").read_text()
    a, b = "<!-- list:begin -->", "<!-- list:end -->"
    readme = readme.split(a)[0] + a + "\n\n" + "\n".join(rows).strip() + "\n\n" + b + readme.split(b)[1]
    put("README.md", readme)

    bundles = [{"name": p["id"], "description": p["about"], "source": "./", "strict": False, "category": "development",
                "license": "MIT", "skills": ["./skills/" + s for s in p["skills"]]} for p in pools]
    put(".claude-plugin/marketplace.json", as_json({
        "name": MARKET, "owner": owner, "description": "%d skills for coding agents, in %d bundles." % (total, len(pools)), "plugins": bundles}))
    if CHECK and stale:
        print("not up to date, run python3 scripts/build.py:\n  " + "\n  ".join(stale))
        return 1
    print("%d skills in %d bundles, %d files %s" % (total, len(pools), len(stale), "written" if not CHECK else "stale"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
