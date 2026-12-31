---
name: repo-map
description: "Gives a short overview of an unknown repository: its largest folders, its languages and where it starts. Use it once at the beginning of work in a repository you do not know."
license: MIT
metadata:
  version: "1.0"
---

# Repository map

1. Run `sh scripts/repo-map.sh` from this skill's folder with the repository's path as its argument. It only reads the names of the files git tracks and prints at most sixty lines.
2. Read the project's own guide first (`AGENTS.md`, `CLAUDE.md`, `README.md`), then the build file the script found.
3. Write down in ten lines or fewer: what the program does, where it starts, where the part your task is about lives, and the commands that build and test it.
4. Open further files only when your task needs them.
