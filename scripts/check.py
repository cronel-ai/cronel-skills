#!/usr/bin/env python3
"""Checks every skill against docs/writing-a-skill.md. Uses only the standard library and no network."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FRONT = {"name", "description", "license", "metadata"}
BANNED = [
    (r"(curl|wget)[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh\b", "downloads and runs a script"),
    (r"\b(cronel|claude|codex|gpt|gemini|copilot|cursor)\b", "names a product or a model"),
    (r"npx skills|skills add", "tells the agent to install a skill"),
    (r"\b(MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT)\b", "shouts"),
    (r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{30,}|sk_live_[A-Za-z0-9]{10,}", "looks like a secret"),
    (r"[\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff]", "has an invisible character"),
]
# The skills whose subject is these files or products may name them.
MAY_NAME = {"write-agents-md": {"claude"}, "write-a-skill": {"claude", "codex"}, "skill-audit": {"claude", "codex"}, "repo-map": {"claude"}, "rules-checklist": {"claude"},
            "llm-cost": {"claude", "gpt", "gemini"}, "mcp-server": {"claude", "codex"}, "parallel-worktrees": {"claude"},
            "untrusted-repo": {"claude", "codex", "cursor", "gemini"}, "agent-loop": {"claude", "gpt", "gemini"},
            "prompt-writing": {"claude", "gpt", "gemini"}}
SHOW_BAD = {"skill-audit", "secrets-hygiene"}  # they quote what they warn about


def front(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return None, text
    data, parent = {}, None
    for line in m.group(1).split("\n"):
        if line.startswith("  ") and parent:
            k, _, v = line.strip().partition(":")
            data[parent][k] = v.strip().strip("\"'")
        elif ":" in line:
            k, _, v = line.partition(":")
            v = v.strip()
            data[k], parent = (v.strip("\"'"), None) if v else ({}, k)
    return data, m.group(2)


def words(text):
    return len(re.sub(r"[`*_#|>-]", " ", text).split())


def check(name, wave_names):
    bad, d = [], ROOT / "skills" / name
    p = d / "SKILL.md"
    if not p.exists():
        return ["no SKILL.md"]
    raw = p.read_text()
    head, body = front(raw)
    if head is None:
        return ["no front matter"]
    if head.get("name") != name:
        bad.append("name does not match the folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        bad.append("name has a form that is not allowed")
    if set(head) - FRONT or FRONT - set(head):
        bad.append("front matter fields: %s" % sorted(set(head) ^ FRONT))
    if head.get("license") != "MIT":
        bad.append("license is not MIT")
    desc = head.get("description", "")
    if not 100 <= len(desc) <= 400:
        bad.append("description has %d characters" % len(desc))
    if not re.search(r"\. Use it (once )?(when|to|for|before|after|at)\b", desc):
        bad.append('description has no second sentence with "Use it when"')
    if ": " in desc and not re.search(r'^description: ["\']', raw, re.M):
        bad.append("description has a colon and needs quotes")
    if not body.lstrip().startswith("# "):
        bad.append("no title")
    if re.search(r"!`|```!", raw):
        bad.append("an exclamation mark right before a backtick: Claude Code may run what follows while it opens the skill")
    n = words(body)
    if not 80 <= n <= 450:
        bad.append("SKILL.md has %d words" % n)
    refs = sorted((d / "references").glob("*.md")) if (d / "references").is_dir() else []
    if len(refs) > 3:
        bad.append("more than three references")
    for r in refs:
        if words(r.read_text()) > 700:
            bad.append("%s has %d words" % (r.name, words(r.read_text())))
        if "references/" + r.name not in body:
            bad.append("SKILL.md does not mention references/" + r.name)
    for f in d.rglob("*"):
        if f.is_symlink():
            bad.append("%s is a link" % f.name)
        elif f.is_file():
            if f.suffix not in {".md", ".sh", ".py", ".mjs", ".json", ".sql", ".yml"}:
                bad.append("%s has a file type that is not expected" % f.name)
            text = f.read_text()
            for pat, why in BANNED:
                for m in re.finditer(pat, text, re.I if "claude" in pat else 0):
                    if m.group(0).lower() in MAY_NAME.get(name, ()) or (name in SHOW_BAD and "names" not in why):
                        continue
                    bad.append("%s %s: %r" % (f.name, why, m.group(0)[:40]))
            if name not in SHOW_BAD and f.suffix in {".sh", ".py", ".mjs"} and re.search(r"\b(curl|wget|fetch\(|urllib|requests\.|https?://)", text):
                bad.append("%s uses the network" % f.name)
    for link in re.findall(r"\]\(([^)#\s]+)", raw):
        if not re.match(r"https?://|mailto:", link) and not (d / link).exists():
            bad.append("broken link " + link)
    for other in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)` skill", raw):
        if other not in wave_names:
            bad.append("mentions a skill that does not exist: " + other)
    if not (ROOT / "sources" / (name + ".md")).exists():
        bad.append("no sources file")
    t = ROOT / "evals" / "triggers" / (name + ".json")
    if not t.exists():
        bad.append("no triggers file")
    else:
        try:
            j = json.loads(t.read_text())
            if len(j["opens"]) < 3 or len(j["stays_closed"]) < 2:
                bad.append("too few triggers")
            if any(name in x.lower() for x in j["opens"]):
                bad.append("a trigger uses the skill's name")
        except (ValueError, KeyError, TypeError) as e:
            bad.append("triggers file: %r" % e)
    return bad


def main():
    pools = json.loads((ROOT / "pools.json").read_text())["pools"]
    listed = [s for p in pools for s in p["skills"]]
    here = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
    only = sys.argv[1:]
    failed = 0
    if not only:
        for s in sorted(set(listed) ^ set(here)):
            print("%s: in pools.json or in skills/, but not in both" % s)
            failed += 1
        for s in {s for s in listed if listed.count(s) > 1}:
            print("%s: listed twice" % s)
            failed += 1
    for s in only or here:
        for b in check(s, set(listed)):
            print("%s: %s" % (s, b))
            failed += 1
    print("%d skills, %d problems" % (len(only or here), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
