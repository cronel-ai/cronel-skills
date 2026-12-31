---
name: desktop-web-app
description: Builds Electron and Tauri desktop apps in which the web page gets only the few powers it needs, with windows, native calls, stored secrets and updates that fit the installed version. Use it when you add a window, a preload script, a native command, a permission or an updater to a desktop app, or when you upgrade Electron or Tauri.
license: MIT
metadata:
  version: "1.0"
---

# Desktop apps made with web code

In a browser, a script that slips into your page can harm that page. In a desktop app it can read files and start programs, if you gave the page a way to. So the border between page and system is the first thing to build.

1. **Look which one it is,** and which version is installed. Before you touch a window, a native call, a permission or an update, read `references/electron.md` or `references/tauri.md`. What you remember is probably from another version.
2. **Give the page errands, not tools:**
   ```ts
   readFile: (path) => ipcRenderer.invoke("read-file", path)       // wrong: any file
   openInvoice: (id) => ipcRenderer.invoke("open-invoice", id)     // right: one errand
   ```
   The native side knows the folder, checks the argument like a server does, and refuses the rest.
3. **Check who is calling.** In Electron every frame can send a message. In Tauri every window may call your own commands until you limit them.
4. **Keep other people's pages out of your window.** Load the app's own files. Refuse navigation and new windows. Hand an outside address to the system's browser only when `new URL(address).protocol` is `https:`. Compare protocol and host, never the start of the text: `https://example.com.evil.test` begins well too.
5. **Do not switch a protection off to make something work:** `sandbox: false`, `nodeIntegration: true`, `webSecurity: false`, no content policy, a permission for all windows. Find the one call that is missing. If you find one switched off already, report it; turning it on can break old code and is a change of its own.
6. **Nothing inside the app is secret.** Anyone can unpack it, so an API key belongs on your server. A person's sign-in token goes into the system's key store, not into local storage.
7. **Take care of updates before the first release.** An app that cannot update cannot be repaired. Keep the signing key in two safe places. Ask before you publish anything.
8. **Try the built and signed app, on each system you ship to.** Content policy, file paths, notifications and updates behave differently from the development window.

Done when, in the built app, the new function works, a call that is not on your list is refused, an outside link opens in the browser, and an update from the last released version to this one went through.
