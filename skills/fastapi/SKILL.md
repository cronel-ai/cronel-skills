---
name: fastapi
description: Writes and upgrades FastAPI code for the installed version, with database sessions that close in time, input that means what the client sent, login checks without gaps and async code that does not block. Use it when you add or change a FastAPI endpoint, dependency, upload or stream, or when a FastAPI update broke the app.
license: MIT
metadata:
  version: "1.0"
---

# FastAPI

FastAPI is still at 0.x: small releases change behaviour, sixteen of them in 2026. What you remember probably fits an older one.

1. **Look at the installed versions first:** `fastapi`, `pydantic` and Python in the lock file. **If FastAPI is 0.126 or later, or you are about to raise it, read `references/versions.md` before you touch models, forms, routes or tests.**
2. **Know when a `yield` dependency closes.** Since 0.118 the code after `yield` runs after the response was sent.
   ```python
   def get_session():
       with Session(engine) as session:
           yield session
           session.commit()   # wrong: the client already has its 200 if this fails
   ```
   Commit in the endpoint. A slow stream also keeps the connection until its end: close the session before you stream, or use `Depends(get_session, scope="function")` (0.121) when the stream does not need it.
3. **An `except` inside such a dependency ends with `raise`.** Otherwise the client gets a 500 and the log stays empty.
4. **Choose `def` or `async def` by what is inside.** A plain `def` runs in a thread. `requests`, a synchronous database driver or `time.sleep` inside `async def` stops every request of that process.
5. **Required, nullable and left out are different things.** `note: str | None` is required and may be null. Only `= None` makes it optional. For a partial update use `model_dump(exclude_unset=True)`, or every field that was left out overwrites the stored one.
6. **Declare what goes out.** The return type or `response_model` filters the answer. Without it, a returned database object shows all its columns. A `JSONResponse` you build goes around the filter. A field that only a subclass has is dropped silently.
7. **Put the login check on the router,** `APIRouter(dependencies=[Depends(require_user)])`, so that the next route cannot forget it. Dependencies do not protect tools opened with `app.mcp()` (0.169): anyone who reaches that server can call them until you pass `auth=`.
8. **Background tasks get ids, not the session.** They open their own. They run in the web process, so work that may not be lost needs a queue.
9. **Before it goes live:** the body size has no limit until you set `max_body_size` (0.164) or the proxy does. Behind a proxy pass its address in `--forwarded-allow-ips`, or redirects point to `http` and every client has the proxy's address.
10. **Test with `with TestClient(app) as client:`.** Without the `with`, start-up code does not run. Clear `app.dependency_overrides` after each test.

Done when each changed route has a test without login, one with a field left out and one with that field `null`, and the tests pass on the installed version without a deprecation warning.
