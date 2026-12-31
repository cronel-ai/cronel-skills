| Claim | Source | Version | Checked |
|---|---|---|---|
| Plain Markdown, the nearest file wins, the person's request comes first | https://agents.md/ | current | 2026-12-31 |
| Context files did not raise success in general and cost about 20% more; agents follow their instructions; overviews do not help to find files | https://arxiv.org/abs/2602.11988 | Feb 2026 | 2026-12-31 |
| Claude Code reads only `CLAUDE.md` when both files exist, unless it imports the other; reads `AGENTS.md` alone from 2.1.277 | https://code.claude.com/docs/en/memory | 2.1.277+ | 2026-12-31 |
| The file is context and not enforced; contradicting rules are picked by chance; a target of under 200 lines | https://code.claude.com/docs/en/memory | current | 2026-12-31 |
| Another agent stops adding such files after 32 KiB in total | https://developers.openai.com/codex/guides/agents-md | current | 2026-12-31 |

"Fewer than 60 lines" is our own advice and stricter than the documentation.
