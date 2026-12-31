# Electron

Checked with Electron 45.8 (December 2026). Only the newest three major versions get fixes, and a new one comes every eight weeks. Look at `node_modules/electron/package.json`.

## Window and preload

The defaults are right: context isolation, sandbox, no Node.js in the page. `nodeIntegration: true` switches the sandbox off as well.

A sandboxed preload cannot use `import`, and its `require` loads only `electron`. Bundle it into one CommonJS file. That is the repair for "module not found", not `sandbox: false`.

```js
onProgress: (cb) => ipcRenderer.on('progress', cb)                       // wrong: the event gives the page access to ipcRenderer
onProgress: (cb) => ipcRenderer.on('progress', (_event, n) => cb(n))     // right
```

Never expose `ipcRenderer.on`, `send` or `invoke` themselves.

## Main process

```js
ipcMain.handle('open-invoice', (event, id) => {
  if (event.senderFrame?.origin !== 'app://bundle') throw new Error('not allowed');
  return openInvoice(InvoiceId.parse(id));
});
win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
win.webContents.on('will-navigate', (event, url) => {
  const { protocol, host } = new URL(url);
  if (protocol !== 'app:' || host !== 'bundle') event.preventDefault();
});
```

Here the app is served from its own protocol, `app://bundle/`. Do not compare `new URL(url).origin` for such an address: in Node it is the text `"null"`, the same for every address of this kind.

- **Permissions are granted when nobody answers.** Set `setPermissionRequestHandler` and `setPermissionCheckHandler` on every session you use, and say no unless you need it.
- **Serve the app from its own protocol,** not from `file://`, whose pages can read every file. Call `registerSchemesAsPrivileged` once, before `ready`, and `protocol.handle` after it. Make sure that the resolved path is still inside the app's folder.
- **With ES modules in the main process,** `await` everything that has to happen before `ready`. A dynamic import without `await` comes too late.
- **Heavy work** belongs in a `utilityProcess`. In the main process it freezes all windows.

## Fuses

Switches in the binary, set when you package:

| Fuse | Default | Set it to |
|---|---|---|
| `RunAsNode` | on | off; `child_process.fork` then throws, use `utilityProcess` |
| `EnableNodeOptionsEnvironmentVariable`, `EnableNodeCliInspectArguments` | on | off |
| `GrantFileProtocolExtraPrivileges` | on | off, once nothing is loaded from `file://` |
| `EnableEmbeddedAsarIntegrityValidation`, `OnlyLoadAppFromAsar` | off | on, together |
| `EnableCookieEncryption` | off | on, but there is no way back: switching it off later destroys the cookies |

Read them back from the packaged app with the command line of `@electron/fuses`.

## What changed

| Version | Change |
|---|---|
| 42 | `npm install` no longer brings the binary; the first start fetches it. In CI run `install-electron`. `ELECTRON_SKIP_BINARY_DOWNLOAD` does nothing. Notifications on macOS need a signed app |
| 43 | File dialogs open in Downloads. Pass `defaultPath` to keep the last folder |
| 44 | `clipboard` answers with promises, `readHTML`, `readImage` and the like are gone, and the page has no `clipboard` module. macOS 12 and 32-bit Windows are out |
| 45 | A sandboxed preload has no `Buffer`, `setImmediate`, `events`, `url` or `timers`. Screen sharing asks for `display-capture`, not `media` |
| 46 (beta) | `safeStorage.encryptString`, `decryptString` and `isEncryptionAvailable` are gone. Use the `…Async` ones, there in 45; they read old data |
| 47 (planned) | `BrowserView` is gone. Use `WebContentsView` |

`decryptStringAsync` resolves to `{ result }`, not to the text. On Linux without a key store the "encrypted" value is not protected: look at `getSelectedStorageBackend()`.

Go up one major version at a time and read its breaking changes. Below 45.1.0, 44.10.0 and 43.8.4 there are published holes; tell the person.

## Release

- macOS: signed and notarized, or updates do not work at all. electron-builder needs the `zip` target beside `dmg` for them.
- Sign every build with the same identity, or macOS asks people for the key store again after each update.
