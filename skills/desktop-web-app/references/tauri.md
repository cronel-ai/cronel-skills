# Tauri

Checked with Tauri 2.13 (December 2026). The `allowlist` of version 1 is gone; capabilities took its place. Look at `src-tauri/Cargo.lock` for the version in use.

## Who may call what

- **Plugins are closed** until a file in `src-tauri/capabilities/` opens them. **Your own commands are open** to every window. Close them in `build.rs`, then allow each one per window:
  ```rust
  fn main() {
      tauri_build::try_build(tauri_build::Attributes::new().app_manifest(
          tauri_build::AppManifest::new().commands(&["open_invoice"]),
      ))
      .unwrap();
  }
  ```
- Every file in `capabilities/` counts, until `tauri.conf.json` lists some; then only those count. A window named in two files gets the sum of both.
- Windows are matched by their label, not by their title. `"windows": ["*"]` is seldom what you want.
- Give a plugin the narrowest permission that works: one folder for `fs`, one address for `http`. For your own commands a scope does nothing by itself; the command has to check it.
- Think twice before you open anything to a remote address. On Linux and Android an iframe cannot be told from the window around it.

## Content policy

There is none until you set `app.security.csp`. Start narrow:

```json
"csp": { "default-src": "'self'", "connect-src": "ipc: http://ipc.localhost" }
```

Tauri adds hashes and nonces, so `'unsafe-inline'` has no effect. Styles that a library adds while running are blocked, often only in the built app. When you cannot avoid them, set `dangerousDisableAssetCspModification` to `["style-src"]`. Do not do it for `script-src`.

## Commands

```rust
#[tauri::command]
fn export(id: String) { … }                            // wrong for slow work: runs on the main thread, the window freezes
#[tauri::command]
async fn export(id: String) -> Result<(), String> { … } // right
```

- An `async` command with `&str` or `State<'_, T>` compiles only when it returns a `Result`.
- Arguments are camelCase in JavaScript: `invoke('export', { invoiceId })` for `invoice_id`.
- An error type has to implement `Serialize`.
- Send large data as `tauri::ipc::Response`; as JSON it is slow.

## Updates

- The signature cannot be switched off. **Whoever loses the private key can never update the installed apps again.** Save it in two places before the first release, and do not make a new one because a build asks for it.
- `TAURI_SIGNING_PRIVATE_KEY` has to be in the real environment; a `.env` file is not read.
- `pubkey` is the text of the key, not a path. `signature` in the update file is the text inside the `.sig` file.
- Set `bundle.createUpdaterArtifacts`, or there is nothing to publish.
- The whole update file is checked first. One incomplete platform stops the update for all.

## Not one browser but three

Windows has WebView2, which renews itself. macOS uses the WebKit of the system, which stands still on a macOS version that Apple no longer supports. Linux uses the `webkit2gtk` of the distribution. A CSS or JavaScript feature that works on your machine may be missing there: compare with the Safari of the oldest macOS you support, and try each system.

For automatic tests, WebdriverIO's Tauri service runs on all three; `tauri-driver` by itself does not run on macOS.

Below 2.11.6 there are published holes that let one window read what was meant for another. Tell the person.
