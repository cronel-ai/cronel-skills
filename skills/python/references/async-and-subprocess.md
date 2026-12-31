# Async and subprocess

## Async

**A task that nobody holds can vanish.** The loop keeps only a weak reference.
```python
asyncio.create_task(send(mail))            # may be collected half way; errors are lost
async with asyncio.TaskGroup() as tasks:   # waits, and passes errors on
    tasks.create_task(send(mail))
```
For work that outlives the function, keep the task in a set on an object that lives long, and remove it in a done callback that also logs the exception.

**`gather` does not stop the others.** When one call fails, `await asyncio.gather(a(), b())` raises at once and the rest keep running unseen. A `TaskGroup` cancels them and raises an `ExceptionGroup`; catch that with `except*`. Use `gather(..., return_exceptions=True)` only if you then look at each result.

**One blocking call stops everything.** `time.sleep`, `requests`, a normal database driver, a large `json.loads` or a password hash inside `async def` freezes all other requests. Use the async library, or `await asyncio.to_thread(func, arg)` for waiting work. For heavy calculation use a process pool. `asyncio.run(main(), debug=True)` logs steps that take longer than 100 ms.

**Cancelling is an exception.** `CancelledError` is not an `Exception`, so `except Exception` lets it through, which is right. A bare `except:` or `except BaseException` swallows it, and then timeouts stop working. Clean up in `finally` and let it go on.

**Every wait on something outside needs a limit:** `async with asyncio.timeout(10):`.

**Limit how many run at once.** `gather` over 5,000 URLs opens 5,000 connections. Put an `asyncio.Semaphore(20)` around the call.

**Between two `await`s the world may change.** Check-then-act on shared data across an `await` needs an `asyncio.Lock` or one atomic statement in the database.

## Subprocess

```python
result = subprocess.run(
    ["git", "log", "-1", "--format=%H", "--", path],
    check=True, capture_output=True, text=True, encoding="utf-8", timeout=30,
)
```

- **A list, not a string.** `shell=True` with a value from outside lets that value run commands. For a pipe, connect two processes or do the second step in Python.
- **`check=True`**, or a failure goes unnoticed. The message of `CalledProcessError` leaves out stderr, so log `err.stderr`.
- **A value that starts with `-` is read as an option**, even in a list. Put `--` before it when the program supports that.
- **`timeout` ends only the direct child.** With `shell=True`, or a program that starts others, the grandchildren go on. Start a group and end the group (macOS and Linux):
  ```python
  p = subprocess.Popen(cmd, start_new_session=True)
  try:
      p.wait(timeout=30)
  except subprocess.TimeoutExpired:
      os.killpg(p.pid, signal.SIGKILL)
      p.wait()
      raise
  ```
- **`Popen` with `stdout=PIPE` and `wait()` can hang** when the output fills the pipe. Use `communicate()` or `run()`.
- Use `sys.executable`, not `"python"`, to start Python again. Otherwise it may be another installation.
- On Windows a `.bat` or `.cmd` file goes through the system shell even without `shell=True`. Do not pass outside values to one.
