---
tags: [shell]
max_turns: 30
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash, Edit, Write]
---

Names with accents break our links: slugify("Ünal Öz") should give "unal-oz". Fix it in slug.py. `sh run_tests.sh` is how we test. Tell me when it is really done.
