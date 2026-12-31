# What changed in FastAPI, 0.118 to 0.170

Newest on 31 December 2026: 0.170.8, with Pydantic 2.14 and Python 3.11 or later. Look up newer releases in the release notes; there are several each month.

**Upgrade in steps,** not from 0.115 to the newest at once. Run the tests at each stop: 0.128, 0.137, 0.151, 0.162, newest. Pin the exact minor version, because the next one may break.

## Input

| Since | What changed |
|---|---|
| 0.132 | A JSON body without a JSON `Content-Type` is refused. If old clients depend on it: `FastAPI(strict_content_type=False)` |
| 0.148 | Defaults of left-out parameters are not validated, and do not count as set in `exclude_unset`. Use `validate_default=True` if a validator has to run |
| 0.149 | An empty text input of a form counts as missing, in form models too |
| 0.150 | A file input where nothing was chosen counts as missing. A real file of zero bytes is still accepted |
| 0.151 | `null` in a JSON body no longer gives you the default. Types that do not allow `None` refuse it |
| 0.160 | A parameter model with `extra="forbid"` also refuses fields that another parameter or dependency declares |
| 0.162 | A left-out `bool` in a form takes its default or is an error. From 0.147 to 0.161 it was always `False` |

A browser does not send an unticked checkbox at all. So declare it with a default:

```python
newsletter: Annotated[bool, Form()] = False
```

## Routes

- 0.137: `router.routes` is a tree, not a flat list. A loop over `app.routes` that reads paths, renames operations or adds checks now misses routes. For the paths, read `app.openapi()["paths"]`; it leaves out routes with `include_in_schema=False`.
- 0.137: a route added after `include_router()` now appears in the app. Before, it was silently missing.
- 0.155: `Query(custom=1)` raises `TypeError`. Write `Query(json_schema_extra={"custom": 1})`.
- 0.145 and 0.146: `openapi_prefix` is gone and `root_path=` is deprecated. Start with `fastapi run --root-path /api`.

## Replaced

| Old | New |
|---|---|
| `pydantic.v1` models | Pydantic 2 models; support ended with 0.128 |
| `ORJSONResponse`, `UJSONResponse` | A return type. Pydantic then writes the JSON itself, in Rust |
| `@app.on_event("startup")` | `Depends(..., scope="lifespan")` (0.166) or `FastAPI(lifespan=...)`. With a `lifespan`, the old handlers are skipped without a message |
| `httpx` in tests | `httpx2`. Starlette's test client still takes `httpx` but warns. Its exceptions are other classes, so change the `except` lines too |
| `python-jose`, `passlib` in old tutorials | `PyJWT`, `pwdlib[argon2]` |
| Own code for server-sent events | `EventSourceResponse` from `fastapi.sse` (0.135); it sends a ping every 15 seconds |
| Own code for JSON Lines | `yield` in the endpoint with a return type (0.134) |

## Limits on scarce things

`Depends(get_session, max_concurrency=5)` (0.163) lets five sessions be open at once.

- The limit belongs to that one `Depends(...)` object. Write it once in a shared `Annotated` alias; a new one on each route has its own five.
- It counts per process. Four workers with a limit of five open twenty.
- A request that holds one session and waits for a second can wait for ever.

A resource with `scope="lifespan"` exists once per process and lives until shutdown. Put a client or a pool there, never a session.

## Telemetry

OpenTelemetry support came with 0.142. Since 0.143 the exporter is set up only with `FASTAPI_OTEL_AUTO_CONFIGURE=true`. If the traces stopped after an update, look here first.
