| Claim | Source | Version | Checked |
|---|---|---|---|
| Release and end dates | https://endoflife.date/python | 3.15.3, 3.14.11 | 2026-12-31 |
| Lazy imports, `frozendict`, `sentinel`, UTF-8 default, `profile` deprecated | https://docs.python.org/3/whatsnew/3.15.html | 3.15 | 2026-12-31 |
| Late annotations, `forkserver`, `except` without brackets, `finally` warning, `get_event_loop()`, asyncio policy goes in 3.16 | https://docs.python.org/3/whatsnew/3.14.html , https://docs.python.org/3/whatsnew/3.15.html | 3.14, 3.15 | 2026-12-31 |
| `NameError` when annotations are read as values | https://docs.python.org/3/library/annotationlib.html | 3.15 | 2026-12-31 |
| 19 modules removed, `TypeIs`, `ReadOnly` | https://docs.python.org/3/whatsnew/3.13.html | 3.13 | 2026-12-31 |
| `distutils` removed, no `setuptools` in a new environment, type parameter syntax | https://docs.python.org/3/whatsnew/3.12.html | 3.12 | 2026-12-31 |
| `TaskGroup`, `tomllib`, `except*`, `datetime.UTC` | https://docs.python.org/3/whatsnew/3.11.html | 3.11 | 2026-12-31 |
| `tarfile` filter `data` is the default since 3.14 | https://docs.python.org/3/library/tarfile.html | 3.14 | 2026-12-31 |
| Arithmetic in one zone ignores the zone; `utcnow()` deprecated since 3.12 | https://docs.python.org/3/library/datetime.html , tried on 3.14.2 | 3.15 docs | 2026-12-31 |
| Tasks are weakly referenced; `CancelledError` is a `BaseException`; a `TaskGroup` cancels the rest | https://docs.python.org/3/library/asyncio-task.html , tried on 3.14.2 | 3.15 docs | 2026-12-31 |
| Debug mode logs slow steps (100 ms) | https://docs.python.org/3/library/asyncio-dev.html | 3.15 docs | 2026-12-31 |
| Batch files on Windows go through the shell; `check`; `timeout` ends the child | https://docs.python.org/3/library/subprocess.html | 3.15 docs | 2026-12-31 |
| The grandchild lives on after `timeout` with `shell=True`; ending the group works | tried on macOS 26.6 | 3.14.2 | 2026-12-31 |
| mypy skips functions without annotations | https://mypy.readthedocs.io/en/stable/command_line.html | 2.5 | 2026-12-31 |
| `uv sync` removes what is not locked; `--locked` and `--frozen` | https://docs.astral.sh/uv/concepts/projects/sync/ | 0.14 | 2026-12-31 |
| Script block, dependency groups | https://docs.astral.sh/uv/guides/scripts/ , https://peps.python.org/pep-0735/ | 0.14 | 2026-12-31 |
| Externally managed environments | https://peps.python.org/pep-0668/ | final | 2026-12-31 |
| Lint rules for the traps: B006, S113, DTZ003, RUF006, ASYNC210, PLW1510 | https://docs.astral.sh/ruff/rules/ | 0.17 | 2026-12-31 |
| `Path` with an absolute part, `re.match` and the last newline, `\d` and other scripts, `Decimal(0.1)` | tried on 3.14.2 | 3.14.2 | 2026-12-31 |
| `httpx2` continues `httpx`; Python 3.11 or later; both still get releases | https://pypi.org/project/httpx2/ , https://pypi.org/project/httpx/ | 2.18.4, 0.29.0 | 2026-12-31 |
| The test client is built on `httpx2`, plain `httpx` is deprecated there | https://www.starlette.io/testclient/ | 1.11 | 2026-12-31 |
