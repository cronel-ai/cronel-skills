# What changed from 3.11 to 3.15

Python 3.15 is current (October 2026). 3.10 no longer gets fixes since October 2026. Before you use something from this list, compare it with `requires-python`.

| Version | You may use | What breaks or warns |
|---|---|---|
| 3.11 | `asyncio.TaskGroup`, `asyncio.timeout()`, `except*`, `datetime.UTC`, `tomllib` | |
| 3.12 | `def first[T](x: list[T]) -> T`, `type Pair = tuple[int, int]` | `distutils` is gone and a new environment has no `setuptools`; `datetime.utcnow()` warns; `"\d"` in a normal string is a `SyntaxWarning` |
| 3.13 | `typing.TypeIs`, `ReadOnly`, `warnings.deprecated` | 19 old modules are gone, among them `cgi`, `crypt`, `telnetlib`, `imghdr` |
| 3.14 | Annotations are read late, `except A, B:` without brackets, `t"…"` strings, `compression.zstd` | See below |
| 3.15 | `lazy import`, `frozendict`, `sentinel`, UTF-8 for `open()` | `profile` warns; use `profiling.tracing` |

## 3.14

- **Annotations are evaluated only when something asks for them.** Quotes around a class that is defined further down are not needed any more, and neither is `from __future__ import annotations`. Keep both while an older version is supported. Libraries that read annotations when the program runs still need the names: something imported only under `if TYPE_CHECKING:` raises `NameError` there.
- **On Linux, `multiprocessing` and `ProcessPoolExecutor` start with `forkserver`, not `fork`.** Workers no longer inherit globals that you filled before. Pass the data as an argument or use an `initializer`, and keep the start behind `if __name__ == "__main__":`. macOS and Windows already worked like this.
- `asyncio.get_event_loop()` raises when no loop is running. Start with `asyncio.run(main())`.
- `return`, `break` or `continue` that leaves a `finally` block gives a `SyntaxWarning`. It throws the current exception away, so fix it.
- `tarfile` refuses links and paths that point outside the target folder. On older versions pass `filter="data"` yourself.
- `except A, B:` is a syntax error on 3.13 and before.

## 3.15

- `lazy import pandas` loads the module at first use. It works at module level only, not inside a function, a class or `try`. An import that fails now fails later, at the first use. Do not make a module lazy when importing it registers something.
- `open()` without `encoding` is UTF-8 everywhere. Files written in the old Windows encoding now fail or change; name their encoding. Keep passing `encoding="utf-8"` while older versions are supported.
- `sentinel("MISSING")` replaces `MISSING = object()` for "no value was passed", and type checkers can follow it.

The asyncio policy functions (`set_event_loop_policy`) go away in 3.16. Pass `loop_factory` to `asyncio.run`.

## Packages

- Development tools go into `[dependency-groups]` in pyproject.toml, a standard that several tools read. `[project.optional-dependencies]` is for features that users install.
- A library states wide ranges in pyproject.toml. An application commits its lock file.
- `uv run` may update the lock file on its own. In CI use `--locked`, which fails when the file is out of date. `--frozen` does not even look.
- A script with its own needs can carry them at the top, and `uv run script.py` reads them:
  ```python
  # /// script
  # requires-python = ">=3.12"
  # dependencies = ["httpx"]
  # ///
  ```
- **`httpx` and `httpx2` are two packages.** `httpx2` (Python 3.11 and later) goes on from `httpx` under another name and gets the more frequent updates. Its responses and exceptions are classes of its own: `except httpx.TimeoutException` does not catch an error from `httpx2`. Use the one the project has, and do not mix them in one call path. The test client of Starlette and FastAPI now wants `httpx2` and warns with the old one; that alone is no reason to change the program's own calls.
- Do not name a file like a module you import: `email.py`, `types.py`, `queue.py`. It is found first.
