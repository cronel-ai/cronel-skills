| Claim | Source | Version | Checked |
|---|---|---|---|
| Plain Markdown; the person's request comes first. The page also says that the nearest file wins; the two rows below show that agents do it differently | https://agents.md/ | current | 2026-12-31 |
| Claude Code joins all files from the top folder down, none replaces another, and on a contradiction it may follow either | https://code.claude.com/docs/en/memory | current | 2026-12-31 |
| Another agent joins them from the top down as well and lets the later one win | https://developers.openai.com/codex/guides/agents-md | current | 2026-12-31 |
| Context files did not raise success in general and cost about 20% more; agents follow their instructions; overviews do not help to find files | https://arxiv.org/abs/2602.11988 | Feb 2026 | 2026-12-31 |
| Claude Code reads only `CLAUDE.md` when both files exist, unless it imports the other; `CLAUDE.local.md` counts for this too; a setting can load both; reads `AGENTS.md` alone from 2.1.277 | https://code.claude.com/docs/en/memory | 2.1.277+ | 2026-12-31 |
| The file is context and not enforced; contradicting rules are picked by chance; a target of under 200 lines | https://code.claude.com/docs/en/memory | current | 2026-12-31 |
| Another agent stops adding such files after 32 KiB in total | https://developers.openai.com/codex/guides/agents-md | current | 2026-12-31 |
| The output style Concise starts with the result and keeps errors, warnings and confirmations complete | https://code.claude.com/docs/en/output-styles | current | 2026-12-31 |
| Shortening the input in telegram style raised the cost about 1.15 times and lowered accuracy; shortening only the output saved cost on most models | https://arxiv.org/abs/2606.24083 | Jun 2026 | 2026-12-31 |

"Fewer than 60 lines" is our own advice and stricter than the documentation. The ready lines in `references/every-session.md` are our own too, and we have not measured them yet.
