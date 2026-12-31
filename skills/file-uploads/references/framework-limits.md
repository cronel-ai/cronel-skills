# Size limits, layer by layer

An upload passes several limits, and the smallest one wins. Write them down for this project, from the outside to the inside: platform, proxy, framework, upload library, storage. Then set them so that **your own code gives the message**, a little below the others.

Look at the installed version; these are defaults and can be changed in the project already.

| Layer | Without a setting | What to know |
|---|---|---|
| nginx | 1 MB | `client_max_body_size`. The answer is its own 413 page, which your client cannot read as JSON |
| Vercel Functions | 4.5 MB | Larger bodies are a beta option. Upload directly to storage instead |
| Express, NestJS on Express | 100 kB for JSON | Does not count for files |
| `multer` | **No limit** | Set `limits: { fileSize, files }` |
| Fastify | 1 MiB | `bodyLimit` does not count for forms with files. `@fastify/multipart` limits each file, not the sum |
| Hono | **No limit** | `bodyLimit({ maxSize })` on the route |
| Next.js server action | 1 MB | `serverActions.bodySizeLimit` |
| FastAPI | **No limit** | `max_body_size` on the app, a router or a route (since 0.164). It counts while reading, also without `Content-Length` |
| Django | 2.5 MB **without files** | See below |
| PHP, Laravel, WordPress | 2 MB a file, 8 MB a request | See below |
| Rails | 10 GiB a form (Rack 3.2.9) | Practically none. Check `blob.byte_size` in a validation |
| Spring Boot | 1 MB a file, 10 MB a request | `spring.servlet.multipart.*` |
| ASP.NET Core | 30,000,000 bytes a request, 128 MB a form | Both count, and IIS has a third one |
| Go `net/http` | **No limit** | `r.Body = http.MaxBytesReader(w, r.Body, n)`. The number in `ParseMultipartForm` only divides memory from disk |

## Three that surprise

**Django.** `DATA_UPLOAD_MAX_MEMORY_SIZE` leaves out the files of a form. `FILE_UPLOAD_MAX_MEMORY_SIZE` only says from which size a file goes to the disk. Neither stops a huge file, and under ASGI the whole request may be on the disk before any check. Set the limit in the proxy, and look at `file.size` in the form.

**PHP.** Above `post_max_size` your script still runs, with empty `$_POST` and `$_FILES`. It looks as if somebody sent an empty form, and often ends in "token missing" or "field required". Compare `CONTENT_LENGTH` with the limit first; Laravel does this and answers 413. Raise `post_max_size` above `upload_max_filesize`, because it holds all files together.

**FastAPI.** Forms have limits of their own: 1,000 fields, 1,000 files and 1 MiB for a text field. They answer 400, while a body that is too large answers 413.

## The type check of the framework

- Laravel: `mimes` and `mimetypes` look at the content. `extensions` looks at the name the user gave; use it together with one of the others, not alone.
- Express, Fastify, Hono, FastAPI and Django hand you the type that the browser claims (`mimetype`, `content_type`). Read the first bytes yourself.
- Active Storage finds the type from the content where it can, and otherwise takes the one that was sent.

## The message

Someone who picks a file that is too large should read the limit and the size of their file, before the upload starts and again if the server refuses it. Test it at each layer: a file just above your own limit, and one far above the proxy's. The second one often shows "network error", because the proxy closes the connection while the browser is still sending.
