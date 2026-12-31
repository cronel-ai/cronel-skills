Electron 45.8.3 and Tauri 2.13.1 were the current releases on 2026-12-31; Electron 46 was a beta (npm and crates.io registries).

| Claim | Source | Version | Checked |
|---|---|---|---|
| Permissions are granted without a handler; check `senderFrame.origin`; what a preload must not expose; compare origins; own protocol; `openExternal` | https://www.electronjs.org/docs/latest/tutorial/security | 45 | 2026-12-31 |
| What a sandboxed preload can use; Node.js integration switches the sandbox off | https://www.electronjs.org/docs/latest/tutorial/sandbox | 45 | 2026-12-31 |
| `origin` of an address with its own protocol is `"null"` in Node | https://url.spec.whatwg.org/#concept-url-origin , tried in Node | current | 2026-12-31 |
| No `import` in a sandboxed preload; `await` before `ready` | https://www.electronjs.org/docs/latest/tutorial/esm | 45 | 2026-12-31 |
| Fuses, their defaults, `fork`, no way back for cookie encryption | https://www.electronjs.org/docs/latest/tutorial/fuses | 45 | 2026-12-31 |
| Changes in 42 to 47 | https://www.electronjs.org/docs/latest/breaking-changes | 42 to 47 | 2026-12-31 |
| Three supported versions, eight weeks | https://www.electronjs.org/docs/latest/tutorial/electron-timelines | current | 2026-12-31 |
| `safeStorage`: `{ result }`, Linux without a key store, same signature | https://www.electronjs.org/docs/latest/api/safe-storage | 45 and 46 | 2026-12-31 |
| Both permission handlers are needed | https://www.electronjs.org/docs/latest/api/session | 45 | 2026-12-31 |
| `registerSchemesAsPrivileged` once and before `ready`; one registration per session | https://www.electronjs.org/docs/latest/api/protocol | 45 | 2026-12-31 |
| Updates on macOS need a signed app; what else needs one | https://www.electronjs.org/docs/latest/tutorial/code-signing , https://www.electronjs.org/docs/latest/api/auto-updater | 45 | 2026-12-31 |
| `zip` target | https://www.electron.build/docs/features/auto-update | 26 | 2026-12-31 |
| Published holes in Electron | https://github.com/electron/electron/security/advisories | 45.1.0, 44.10.0, 43.8.4 | 2026-12-31 |
| Own commands are open to all windows; `AppManifest::commands`; active files, sum, label; iframe on Linux and Android | https://v2.tauri.app/security/capabilities/ | 2.13 | 2026-12-31 |
| The command checks its scope itself | https://v2.tauri.app/security/scope/ | 2.13 | 2026-12-31 |
| Content policy only when set; nonces; `dangerousDisableAssetCspModification` | https://v2.tauri.app/security/csp/ | 2.13 | 2026-12-31 |
| Main thread, borrowed arguments, camelCase, errors, `Response` | https://v2.tauri.app/develop/calling-rust/ | 2.13 | 2026-12-31 |
| Update signature, lost key, `.env`, the whole file is checked | https://v2.tauri.app/plugin/updater/ | 2.13 | 2026-12-31 |
| `allowlist` removed | https://v2.tauri.app/start/migrate/from-tauri-1/ | 2.0 | 2026-12-31 |
| Which browser on which system | https://v2.tauri.app/reference/webview-versions/ | current | 2026-12-31 |
| Tests on three systems | https://v2.tauri.app/develop/tests/webdriver/ | current | 2026-12-31 |
| Published holes in Tauri | https://github.com/tauri-apps/tauri/security/advisories | 2.11.6 | 2026-12-31 |
