| Claim | Source | Version | Checked |
|---|---|---|---|
| Newest releases and the Python and Pydantic versions they need | https://pypi.org/project/fastapi/, https://pypi.org/project/pydantic/ | 0.170.8, 2.14.4 | 2026-12-31 |
| Every change with a version number; sixteen releases of 2026 have a "Breaking Changes" section (our count) | https://fastapi.tiangolo.com/release-notes/ | 0.118 to 0.170 | 2026-12-31 |
| Code after `yield` runs after the response since 0.118; closing early for streams; concurrency limits per object, process and event loop; two sessions in one request can block; ids for background tasks | https://fastapi.tiangolo.com/advanced/advanced-dependencies/ | 0.170 | 2026-12-31 |
| `scope="function"`; `except` without `raise` leaves the log empty; after a response no other can be sent | https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/ | 0.170 | 2026-12-31 |
| `def` runs in a thread pool, dependencies too | https://fastapi.tiangolo.com/async/ | 0.170 | 2026-12-31 |
| Only a default makes a parameter optional | https://fastapi.tiangolo.com/tutorial/query-params-str-validations/ | 0.170 | 2026-12-31 |
| `exclude_unset` for partial updates | https://fastapi.tiangolo.com/tutorial/body-updates/ | 0.170 | 2026-12-31 |
| The return type filters the output | https://fastapi.tiangolo.com/tutorial/response-model/ | 0.170 | 2026-12-31 |
| A `Response` returned directly is not converted or filtered; `orjson` or a response model | https://fastapi.tiangolo.com/advanced/custom-response/ | 0.170 | 2026-12-31 |
| Fields of a subclass are left out when the type names the parent | https://pydantic.dev/docs/validation/latest/concepts/serialization/ | 2.14 | 2026-12-31 |
| Dependencies do not apply to MCP tools; `auth=` | https://fastapi.tiangolo.com/tutorial/mcp/ | 0.170 | 2026-12-31 |
| Background tasks run in the same process | https://fastapi.tiangolo.com/tutorial/background-tasks/ | 0.170 | 2026-12-31 |
| No body limit by default; `max_body_size` | https://fastapi.tiangolo.com/advanced/request-body-limits/ | 0.170 | 2026-12-31 |
| `--forwarded-allow-ips`, `--root-path` | https://fastapi.tiangolo.com/advanced/behind-a-proxy/ | 0.170 | 2026-12-31 |
| `with TestClient(app)` runs start-up; `on_event` is deprecated and skipped when a `lifespan` is given | https://fastapi.tiangolo.com/advanced/testing-lifespan/, https://fastapi.tiangolo.com/advanced/lifespan/ | 0.170 | 2026-12-31 |
| The test client prefers `httpx2` and warns with `httpx` | https://github.com/Kludex/starlette/blob/main/starlette/testclient.py | main | 2026-12-31 |
| `PyJWT` and `pwdlib` | https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/ | 0.170 | 2026-12-31 |
| Server-sent events with a ping every 15 seconds | https://fastapi.tiangolo.com/tutorial/server-sent-events/ | 0.170 | 2026-12-31 |

The stops for a stepwise upgrade are our own choice: each comes right after a group of breaking changes.
