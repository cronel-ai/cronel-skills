# Files that survive a crash, and a test that dies

## Replace a file whole

```python
import os, tempfile

def write_atomic(path, data: bytes):
    folder = os.path.dirname(os.path.abspath(path))
    fd, temp = tempfile.mkstemp(dir=folder, prefix=".saving-")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        if os.path.exists(path):
            os.chmod(temp, os.stat(path).st_mode & 0o777)
        os.replace(temp, path)
    except BaseException:
        os.unlink(temp)
        raise
    folder_fd = os.open(folder, os.O_RDONLY)
    try:
        os.fsync(folder_fd)
    finally:
        os.close(folder_fd)
```

What gets left out most often:

- **Same folder.** A rename between two mounted file systems fails with `EXDEV`. A fallback that copies is not atomic any more.
- **Rights.** `mkstemp` makes a file only its owner can read. Without the `chmod`, another service can no longer open the result.
- **Links.** If `path` is a symbolic link, the rename replaces the link, not its target. Resolve it first with `os.path.realpath`.
- **The folder.** On Linux, `fsync` on the file does not promise that its name in the folder is on disk. That needs an `fsync` on the folder. Windows cannot open a folder this way; skip it there.
- **macOS.** `fsync` hands the data to the drive, which may still hold it in its cache. For data that has to survive a power cut, use `fcntl(fd, F_FULLFSYNC)`.
- **Go.** `os.Rename` is not atomic outside Unix, even in one folder.
- **Left-overs.** A crash before the rename leaves `.saving-*` behind. Remove old ones at start-up, once you hold the lock.

Flushing costs time. Leave it out for a cache that can be built again.

## Hold a lock

A lock taken with `flock` goes away when the last copy of its file descriptor is closed. A child process that inherited the descriptor keeps the lock alive after the parent died. Open the lock file so that children do not inherit it (`O_CLOEXEC`).

## Append to a log

The last line can be half written after a crash. End each record with a newline and, when reading, drop a last line without one. A broken line in the middle is a different fault: report it.

Several files that have to change together, or many small updates, are a reason to use SQLite instead of a format of your own.

## A test that dies

Give the program named points, and let the test choose one:

```python
def crash_point(name):
    if os.environ.get("CRASH_AT") == name:
        os._exit(1)          # no finally, no exit handlers, no flush
```

```python
def run(folder, crash_at=None):
    env = dict(os.environ, CRASH_AT=crash_at or "")
    return subprocess.run([sys.executable, "job.py", str(folder)], env=env).returncode

def test_same_result_wherever_it_died(tmp_path):
    clean = tmp_path / "clean"; clean.mkdir()
    run(clean)
    for point in ["after-intent", "after-charge", "after-save"]:
        folder = tmp_path / point; folder.mkdir()
        assert run(folder, crash_at=point) != 0    # it really died there
        assert run(folder) == 0
        assert state(folder) == state(clean), point
```

`state` returns what a user of the result sees: rows, files, calls that a fake service received. The first assertion matters. A point whose name was changed is never reached, and then the test proves nothing.

An exception raised in the test process is not a crash. It runs `finally` blocks, so it hides exactly the fault you are looking for.
