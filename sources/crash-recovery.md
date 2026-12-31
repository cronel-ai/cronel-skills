Where the emphasis comes from: our own reviews of work done by coding agents. A recurring finding was: work cut off half way by a crash or a restart.

| Claim | Source | Version | Checked |
|---|---|---|---|
| A rename replaces the target in one step and fails with `EXDEV` between mounts | https://man7.org/linux/man-pages/man2/rename.2.html | current | 2026-12-31 |
| The folder needs its own `fsync` | https://man7.org/linux/man-pages/man2/fsync.2.html | current | 2026-12-31 |
| `F_FULLFSYNC` asks the drive to write its cache | https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/fsync.2.html | archive | 2026-12-31 |
| `flock` ends when all copies of the descriptor are closed | https://man7.org/linux/man-pages/man2/flock.2.html | current | 2026-12-31 |
| `os.replace` is atomic when it succeeds and may fail across file systems; `os._exit` skips clean-up | https://docs.python.org/3/library/os.html | 3.14 | 2026-12-31 |
| `mkstemp` makes a file that only its owner can read | https://docs.python.org/3/library/tempfile.html | 3.14 | 2026-12-31 |
| `os.Rename` is not atomic outside Unix | https://pkg.go.dev/os#Rename | 1.27 | 2026-12-31 |
| 10 seconds until `SIGKILL` for Linux containers | https://docs.docker.com/reference/cli/docker/container/stop/ | current | 2026-12-31 |
| 30 seconds of grace for a pod | https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/ | current | 2026-12-31 |
| `write_atomic` and the crash test | run on Python | 3.14 | 2026-12-31 |
