#!/usr/bin/env python3
"""Runs the cases in evals/cases with and without the skills and writes evals/results.json.

  python3 scripts/measure.py [case ...] [--runs 3] [--model claude-sonnet-5-6] [--jobs 3]

Needs Claude Code 2.1.269 or later. It uses your own account and counts against its limits.
The bundle that holds the case's skill is loaded, about eight skills, so a case also shows whether the right one is opened.
With --named, a line in the project's guide names the skill, as the README recommends.
"""
import argparse, datetime, fcntl, json, pathlib, re, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
a = argparse.ArgumentParser()
a.add_argument("cases", nargs="*")
a.add_argument("--runs", type=int, default=3)
a.add_argument("--model", default="claude-sonnet-5-6")
a.add_argument("--judge", default="claude-sonnet-5-6")
a.add_argument("--jobs", type=int, default=3)
a.add_argument("--named", action="store_true", help="name the skill in the instructions of both arms")
a.add_argument("--keep", action="store_true", help="keep the folder of each run and print where it is")
a.add_argument("--no-shell", action="store_true", help="leave out the cases tagged shell; no Bash is granted")
o = a.parse_args()

cases = o.cases or sorted(p.name for p in (ROOT / "evals/cases").iterdir() if p.is_dir())
if o.no_shell:
    cases = [c for c in cases if "tags: [shell]" not in (ROOT / "evals/cases" / c / "prompt.md").read_text()]
tools = ["Edit", "Write"] + ([] if o.no_shell else ["Bash"])


def skill_of(case):
    return re.search(r"\?([a-z0-9-]+)\"'", (ROOT / "evals/cases" / case / "graders/opened.md").read_text()).group(1)


pools = [p["skills"] for p in json.loads((ROOT / "pools.json").read_text())["pools"]]
load = sorted({s for c in cases for p in pools if skill_of(c) in p for s in p})
with tempfile.TemporaryDirectory(prefix="skills-") as t:
    t = pathlib.Path(t)
    (t / ".claude-plugin").mkdir()
    (t / ".claude-plugin/plugin.json").write_text('{"name": "under-test", "version": "0.0.0", "description": "The skills under test"}')
    for s in load:
        shutil.copytree(ROOT / "skills" / s, t / "skills" / s)
    for c in cases:
        shutil.copytree(ROOT / "evals/cases" / c, t / "evals" / c)
        if o.named:
            p = t / "evals" / c / "prompt.md"
            p.write_text(p.read_text().replace("---\n", "---\nappend_system_prompt: \"This project's guide says: use the skill %s before you start.\"\n" % skill_of(c), 1))
    out = t / "result.json"
    subprocess.run(["claude", "plugin", "eval", str(t), "--runs", str(o.runs), "--model", o.model, "--judge-model", o.judge, "-j", str(o.jobs),
                    "--scaffold", "--trust-plugin", "--no-publish", "--threshold", "0", "--json", str(out)] + (["--keep-temp"] if o.keep else []) + ["--allow-tools"] + tools, cwd=t)
    if not out.exists():
        sys.exit("no result was written")
    raw = json.loads(out.read_text())
    for c in raw["cases"]:
        for arm, runs in c["arms"].items():
            for r in runs:
                if r.get("error"):
                    print("ERROR", c["name"], arm, r["error"][:200])
                print(c["name"], arm, r["score"], {g["name"]: g.get("passed") for g in r["graders"]}, r["tracePath"] if o.keep else "")
now = datetime.datetime.now()
keep = ROOT / "evals/runs"
keep.mkdir(exist_ok=True)
(keep / ("%s-%s-%s%s.json" % (now.strftime("%Y%m%d-%H%M%S"), cases[0], o.model, "-named" if o.named else ""))).write_text(json.dumps(raw, indent=1))

# One line for each case and model in evals/results.json; a new run replaces the old line.
# The lock lets several runs finish at the same time.
f = ROOT / "evals/results.json"
lock = open(keep / ".lock", "w")
fcntl.flock(lock, fcntl.LOCK_EX)
lines = json.loads(f.read_text())["cases"] if f.exists() else []
for c in raw["cases"]:
    w, n = c["arms"]["with"], c["arms"].get("without", [])
    if any(r.get("error") for r in w + n):
        print("not recorded, a run had an error:", c["name"])
        continue
    line = {"skill": skill_of(c["name"]), "case": c["name"], "model": o.model, "named": o.named, "date": now.strftime("%Y-%m-%d"), "runs": len(w),
            "without": round(sum(r["score"] for r in n) / len(n), 2), "with": round(sum(r["score"] for r in w) / len(w), 2),
            "opened": sum(any(g["name"] == "opened" and g["passed"] for g in r["graders"]) for r in w)}
    lines = [x for x in lines if (x["case"], x["model"], x["named"]) != (line["case"], line["model"], line["named"])] + [line]
f.write_text(json.dumps({"cases": sorted(lines, key=lambda x: (x["skill"], x["case"], x["model"], x["named"]))}, indent=2) + "\n")
