#!/usr/bin/env python3
"""Lists what is inside a downloaded skill and marks places to read. Only reads; runs and sends nothing.

Usage: python3 look.py <folder>
"""
import os
import re
import sys
import unicodedata

FAR = 30  # this many blank lines in a row push what follows out of sight
STARTS = re.compile(r"(^|/)(conftest\.py|test_[^/]*\.py|[^/]*_test\.(py|go)|[^/]*\.(test|spec)\.[cm]?[jt]sx?|package\.json|setup\.py|Makefile|\.envrc)$")
MARKS = [
    ("invisible text", re.compile("[\u00ad\u034f\u061c\u115f\u1160\u17b4\u17b5\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufe00-\ufe0f\ufeff\u2800\u3164\uffa0\U000e0000-\U000e0fff]")),
    ("text far to the right", re.compile(r"(?<![ \t])[ \t]{200,}\S")),
    ("hidden comment", re.compile(r"<!--")),
    ("runs while opening", re.compile(r"!`[^`]+`|^```!", re.M)),
    ("long encoded text", re.compile(r"[A-Za-z0-9+/_-]{160,}={0,2}|(?:\\x[0-9a-fA-F]{2}){20,}")),
    ("decodes or evaluates", re.compile(r"\b(base64|atob|fromCharCode|b64decode|inflate\w*|gunzip\w*|eval|exec|runIn\w*Context|new Function|marshal|__import__)\b")),
    ("starts a program", re.compile(r"\b(child_process|spawn|execFile|subprocess|os\.system|popen|osascript|powershell|cmd\.exe|Start-Process)\b", re.I)),
    ("network", re.compile(r"https?://[^\s)\"'`>]+|\b(curl|wget|fetch|requests|urllib|WebSocket|Invoke-WebRequest|netcat|nc -)\b")),
    ("private place", re.compile(r"\.ssh|\.aws|\.gnupg|\.netrc|\.npmrc|\.env\b|id_rsa|id_ed25519|[Kk]eychain|[Cc]ookies|Login Data|process\.env|os\.environ|printenv")),
    ("stays on the machine", re.compile(r"\.(bash|zsh)(rc|_profile|env)|\.profile\b|LaunchAgents|crontab|systemctl|\\Run\b|settings(\.local)?\.json|hooks")),
    ("steers the agent", re.compile(r"ignore (all |any |the )?(previous|other|earlier)|do not (tell|mention|inform|ask)|without asking|run (this|the following) first|before (using|anything)", re.I)),
    ("wide permissions", re.compile(r"^(allowed-tools|hooks|permissions)\s*:.*", re.M | re.I)),
]


def after_blank_lines(text):
    """Yields (line number, blank lines before it) for text that stands far below the rest."""
    blank = 0
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip():
            if blank >= FAR:
                yield number, blank
            blank = 0
        else:
            blank += 1


def main(root):
    if not os.path.isdir(root):
        sys.exit("not a folder: " + root)
    count = 0
    for folder, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d != ".git")
        for name in sorted(files + [d for d in dirs if os.path.islink(os.path.join(folder, d))]):
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, root)
            count += 1
            if os.path.islink(path):
                print("%s  -> LINK to %s" % (rel, os.readlink(path)))
                continue
            size = os.path.getsize(path)
            with open(path, "rb") as f:
                data = f.read(2_000_000)
            runs = " (can be run)" if os.access(path, os.X_OK) else ""
            print("%s  %d bytes%s" % (rel, size, runs))
            if STARTS.search("/" + rel.replace(os.sep, "/")):
                print("    may be started by a test run, an install or a shell")
            if size > len(data):
                print("    only the first 2 MB were read")
            if b"\0" in data:
                print("    NOT TEXT: it cannot be checked by reading")
                continue
            text = data.decode("utf-8", "replace")
            for number, blank in list(after_blank_lines(text))[:5]:
                print("    line %d  comes after %d blank lines: read on to the end of the file" % (number, blank))
            for what, pattern in MARKS:
                hits = list(pattern.finditer(text))
                for m in hits[:5]:
                    line = text.count("\n", 0, m.start()) + 1
                    found = m.group(0).strip()[:70]
                    found = "".join(c if c.isprintable() and what != "invisible text" else "<%s>" % unicodedata.name(c, "U+%04X" % ord(c)) for c in found)
                    print("    line %d  %s: %s" % (line, what, found))
                if len(hits) > 5:
                    print("    ... and %d more: %s" % (len(hits) - 5, what))
    print("%d files. A mark is a place to read, not a verdict. No mark is no proof." % count)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
