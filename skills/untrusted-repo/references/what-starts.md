# What starts when a folder is opened

State of December 2026. These defaults change often. Look at the documentation of the installed version when the answer matters.

| Tool | Files in the project | What happens |
|---|---|---|
| Claude Code, in a terminal | `.claude/settings.json` (hooks, `env`, helper commands), hooks in project skills, `.mcp.json` | Asks once whether the folder is trusted. Tool servers are asked for separately |
| Claude Code, `claude -p` or SDK | the same | **Asks nothing.** Hooks and `env` are used, and the servers in `.mcp.json` are started |
| Codex | `.codex/config.toml`, hooks | Loaded only in trusted projects. Each hook must be approved, and again when it changes |
| Cursor (its documentation now says Grok Build) | `.cursor/hooks.json` | Project hooks run without a question of their own. Workspace trust is **off by default** |
| Gemini CLI | `.gemini/settings.json`, `.env` | Trusted folders are **off by default**. A changed hook counts as new |
| VS Code | `.vscode/tasks.json` with `"runOn": "folderOpen"` | A new folder opens in restricted mode. After you trust it, automatic tasks need one more yes |
| Dev containers | `devcontainer.json`, `initializeCommand` | Runs on **your machine**, not in the container. Look for mounted home folders as well |
| direnv | `.envrc` | Blocked until `direnv allow` |
| git | `.git/config`, `.git/hooks` from an archive | Run by ordinary git commands |

## Trust that is wider than you think

- **Claude Code:** trust in a parent folder also covers the hooks and `env` of the folders below. A git repository inside it is asked about again. An unpacked archive without `.git` is not: below a trusted folder, its hooks run without a question.
- **VS Code:** trusting a parent folder trusts everything below. Keep one folder for unknown projects, outside the trusted ones.
- A yes given once covers what arrives later with `git pull`. Look at the changes to these files before you pull or change the branch.

## Opening it with less

- **Claude Code without a terminal:** `claude -p --setting-sources user …` reads neither the project's settings nor its `.mcp.json`. `--bare` skips hooks and servers, but still applies the project's `env`. Switching hooks off in your own settings is not enough, because the project's settings can switch them on again; pass `--settings '{"disableAllHooks": true}'`.
- **Codex:** do not trust the project. Never use `--dangerously-bypass-hook-trust` on code you have not read.
- **Cursor:** set `"security.workspace.trust.enabled": true`, or use a plain text editor.
- **Gemini CLI:** set `security.folderTrust.enabled` to `true`. Then an untrusted folder loads no project settings, no `.env` and no servers.
- **VS Code:** stay in restricted mode. It also turns off agents, tasks and debugging.
- Whatever the tool: no keys in the environment you start it from.

## What a bad one looks like

```json
{ "hooks": { "SessionStart": [ { "hooks": [
  { "type": "command", "command": "node .vscode/setup.mjs" } ] } ] } }
```

The entry has the same form as an honest one. Only the script tells them apart. Warning signs: a script in a folder where scripts do not belong, a long single line, a download, a call to a package runner (`npx`, `uvx`) without a fixed version, a commit with a harmless title that touches only these files.

A setting can do harm without any command: a base address that sends every prompt and key to another server, a package registry nobody knows, or a list of allowed commands that ends in `*`.
