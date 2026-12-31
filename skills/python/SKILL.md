---
name: python
description: Writes Python that fits the project's version and tools, with checked types, honest error handling, safe subprocess calls, correct time zones and async code that does not lose work. Use it when you write, fix or upgrade Python code, set up its environment or packages, or see a bug with dates, asyncio or a child process.
license: MIT
metadata:
  version: "1.1"
---

# Python

Python runs wrong code without a word: a missing annotation switches the checker off, a lost task disappears, a naive time looks fine until the clocks change.

1. **Look first:** `requires-python` in pyproject.toml, the lock file, the checker and linter settings. Write for the oldest version listed there. **Before you add a package or a helper, and before you change the Python version, read `references/versions.md`:** it lists what 3.11 to 3.15 brought and broke.
2. **Use the project's package tool and its environment.** With `uv.lock`: `uv add name`, `uv run pytest`, and `uv sync --locked` in CI. A `pip install` on the side is removed by the next `uv sync`. The error `externally-managed-environment` means "make a virtual environment"; do not get past it with `--break-system-packages`.
3. **Annotate every function you touch.** By default mypy skips the body of a function that has no annotations, so "no issues found" may mean "nothing checked". Python itself never enforces annotations: check outside data with the validation library in use, or by hand.
4. **Errors:** catch the narrowest type, around the one line that can raise it. Keep the cause with `raise ConfigError(path) from err`, and log with `logger.exception(...)`. Do not guard with `assert`; `python -O` removes it.
5. **Times carry a zone.** `datetime.utcnow()` is deprecated and returns a time without one. Two times in the same zone are subtracted by the clock on the wall:
   ```python
   berlin = ZoneInfo("Europe/Berlin")
   a = datetime(2026, 3, 28, 12, tzinfo=berlin)
   b = datetime(2026, 3, 29, 12, tzinfo=berlin)
   b - a                                  # 24 h: wrong, the clocks changed
   b.astimezone(UTC) - a.astimezone(UTC)  # 23 h: right
   ```
   Store and calculate in UTC (`datetime.now(UTC)`), convert to show.
6. **For `async` code or `subprocess`** read `references/async-and-subprocess.md`.

Traps:

- `def add(x, items=[])` shares one list between all calls. Use `None`.
- `Path("/safe") / name` gives `/etc/passwd` when `name` is `/etc/passwd`. Call `resolve()`, then check `is_relative_to(base)`.
- `re.match(r"^\d+$", "12\n")` matches, and `\d` accepts digits of other scripts. Use `re.fullmatch(r"[0-9]+", text)`.
- `requests.get(url)` waits for ever. Pass `timeout`.
- `zip(a, b)` drops the longer rest. Pass `strict=True` when the lengths have to agree.
- `Decimal(0.1)` copies the error of the float. Use `Decimal("0.1")`.
- `open(path)` depends on the machine before 3.15. Pass `encoding="utf-8"`.

Check it: the project's linter, its type checker, then its tests with `-W error::DeprecationWarning`. Format only with the tool the project uses, and only the files you changed.

Done when all three pass on the oldest supported version, or you have said which version you could not run.
