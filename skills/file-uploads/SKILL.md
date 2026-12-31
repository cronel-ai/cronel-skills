---
name: file-uploads
description: Accepts, stores and serves uploaded files with limits that hold, safe names, signed direct upload and an access check on every download. Use it when you add an avatar, attachment, import, video or document upload, or when large uploads fail or stop halfway.
license: MIT
metadata:
  version: "1.1"
---

# File uploads

Everything the browser says about a file is a claim: its name, its type and its size. Check what arrived.

1. **Settle the facts first:** who uploads, which types, how large, who may download, how long it is kept. Ask if it is not written anywhere.
2. **Set the size limit where the bytes arrive,** at the proxy, the framework and the storage. `Content-Length` and a check in the browser are only hints, so count while reading and stop at the limit. Several frameworks have no limit for files, and some hosting platforms refuse a few megabytes: **before you set the limit, read `references/framework-limits.md`.** Add a limit per account.
3. **Decide the type from the content.** Keep a short list of allowed types and set the extension yourself. Encode images again: this removes hidden content, and with most libraries the location data too (check). SVG and HTML can run scripts; do not show them from your own domain.
4. **Make the name yourself.**
   ```ts
   // wrong: a stranger picks the path and can overwrite a file
   const key = `uploads/${file.name}`;
   // right: the original name is only text in the database
   const key = `uploads/${accountId}/${crypto.randomUUID()}`;
   ```
   Store outside the web root or in a private bucket. A random name in a public bucket is not access control.
5. **Large files go straight to storage** with a signed link, not through your server. The limits have to be part of the signature; read `references/direct-upload.md` before you sign one.
6. **A new file is not ready.** Save it as `pending`, check it, then set `ready`. Serve only `ready` files. When people send files to each other, scan them in between.
7. **Check access on every download,** by id and account. Then send the file or a signed link that ends within minutes, with:
   ```
   Content-Disposition: attachment
   X-Content-Type-Options: nosniff
   Cache-Control: private
   ```
   To show files inside the page, use a separate domain without your cookies.
8. **Open images, archives and documents with care:** `references/images-and-archives.md`.
9. **Clean up.** Delete the file with its record, and remove `pending` files and unfinished parts after a day.

Test: one byte over the limit, an empty file, a program renamed to `.png`, the name `../../x`, an emoji name, the same name twice, an SVG with a script, a cut connection at 90%, and another account's file id.

Done when each of these gives a clear message or a refusal, nothing is left behind in storage, and a normal file comes back byte for byte.
