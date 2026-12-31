# Sanitizers and hardening

Checked on 2026-12-31. The flags are for GCC and Clang; look up those of any other compiler. The lines about Apple clang 17 were tried on a Mac.

## Which one finds what

| Flag | Finds | Limits |
|---|---|---|
| `address` | Reads and writes outside a block, use after free, double free | Not together with `thread` |
| `undefined` | Signed overflow, bad shifts, wrong alignment, null | Goes on after an error unless you add `-fno-sanitize-recover=all` |
| `thread` | Data races | A build of its own |
| `memory` | Use of values that were never set | Clang only. Every library has to be built with it, or it reports errors that are none. Not on a Mac. |
| `leak` | Lost memory | Part of `address` on Linux, and on there by default |

Pass the flags to the compiler and to the linker. They find only what the tests run, so add a test with the input that is empty, too long, or cut off in the middle.

With CMake:

```
cmake -B build-san -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_C_FLAGS="-fsanitize=address,undefined -fno-sanitize-recover=all -fno-omit-frame-pointer" \
  -DCMAKE_CXX_FLAGS="-fsanitize=address,undefined -fno-sanitize-recover=all -fno-omit-frame-pointer"
```

## If it does not behave

- **Does it work at all?** Compile five lines that write past the end of an array. If that gives no report, a clean run of the tests means nothing.
- **On a Mac, the program hangs or crashes at the start:** on macOS 26.4 and later this happens to `address` and `thread` builds from Xcode 26.3 and older. Xcode 26.4 repairs it. Set a time limit on the run, and use Linux or a container until then.
- **`undefined` works alone** on such a Mac, so use at least that.
- **Leaks on a Mac:** `-fsanitize=leak` does not exist there. Use `leaks -atExit -- ./program`, or run it on Linux.
- Do not add a suppression to make a run green. Write one only for a library you cannot change, with the reason next to it.

## Release builds

These stop a program at the error instead of letting it go on. Use what the project has; propose the rest, and measure if speed matters.

| Flag | What it does |
|---|---|
| `-D_FORTIFY_SOURCE=3` | Checks sizes in `memcpy`, `strcpy` and others. Needs `-O1` or more. |
| `-D_LIBCPP_HARDENING_MODE=_LIBCPP_HARDENING_MODE_FAST` | libc++ (Apple, Clang): stops at `vector[i]` outside the range. Meant for production. |
| `-D_GLIBCXX_ASSERTIONS` | libstdc++ (GCC): the same kind of check. On by itself only without optimisation. |
| `-fstack-protector-strong` | Notices some writes past the end of a local array |
| `-fhardened` | GCC 14 and later, on Linux: several of these in one |

`-Werror` belongs in the project's own checks, not in source that others build: their newer compiler has new warnings.

## More warnings for lifetimes

`-Wall -Wextra` is the start. Clang 23 adds `-Wlifetime-safety`, which follows references and views through a function. Older compilers and Apple clang 17 do not know it. No warning is no proof.
