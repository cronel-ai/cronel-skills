| Claim | Source | Version | Checked |
|---|---|---|---|
| A worm added a `SessionStart` hook and a `folderOpen` task to repositories; opening a clone was enough; engineers and agents who only looked were hit | https://isc.sans.edu/diary/33218 | 5 August 2026 | 2026-12-31 |
| Files such as `.vscode/setup.mjs` and `.claude/settings.json` among the traces | https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/ | 2026 | 2026-12-31 |
| git: a clone brings no hooks or config; a `.git` folder from an archive does, and git runs them; `git clone --no-local` for a clean copy | https://git-scm.com/docs/git | current, section Security | 2026-12-31 |
| Claude Code: what is used with trust in a parent folder and with `-p`; nested repositories; `--setting-sources user`, `--bare`, `disableAllHooks` | https://code.claude.com/docs/en/permissions | current, "What runs before you trust a folder" | 2026-12-31 |
| Claude Code: hooks wait for the trust question in a terminal; `-p` treats the folder as trusted | https://code.claude.com/docs/en/hooks | current, "Workspace trust" | 2026-12-31 |
| Codex: hooks only from trusted projects, approval bound to the hash of the hook | https://learn.chatgpt.com/docs/hooks | current | 2026-12-31 |
| Cursor: project hooks run without a separate trust step | https://cursor.com/docs/hooks | current; leads to docs.grok.com | 2026-12-31 |
| Cursor: workspace trust is off by default, and how to turn it on | https://cursor.com/docs/agent/security | current; leads to docs.grok.com | 2026-12-31 |
| Gemini CLI: trusted folders are off by default; what an untrusted folder does not load | https://geminicli.com/docs/cli/trusted-folders/ | current | 2026-12-31 |
| Gemini CLI: a changed project hook counts as new | https://geminicli.com/docs/hooks/ | current | 2026-12-31 |
| VS Code: restricted mode for new folders; parent folders; what is turned off | https://code.visualstudio.com/docs/editing/workspaces/workspace-trust | current | 2026-12-31 |
| VS Code: `folderOpen` tasks need trust and one permission | https://code.visualstudio.com/docs/debugtest/tasks | current | 2026-12-31 |
| Dev containers: `initializeCommand` runs on the host | https://containers.dev/implementors/json_reference/ | current | 2026-12-31 |
| direnv blocks a file until it is allowed | https://direnv.net/man/direnv.1.html | current | 2026-12-31 |

The search lines, the view with `cat -v` and the clean clone were run on a made-up repository with git 2.50.1 on this day. The warning signs are judgement.
