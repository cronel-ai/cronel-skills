# Standards and compilers

Checked on 2026-12-31. Run `cc --version` and `c++ --version`, and look at what the build passes.

## Without a standard in the build, the compiler chooses

| Compiler | C | C++ |
|---|---|---|
| GCC 14 | gnu17 | gnu++17 |
| GCC 15 | gnu23 | gnu++17 |
| GCC 16 | gnu23 | gnu++20 |
| Clang 23 | gnu17 | gnu++17 |
| Apple clang 17 (Xcode 26.1) | gnu17 | gnu++14 |

So the same code can build on one machine and fail on the next. Ask a compiler with `cc -dM -E -x c /dev/null | grep __STDC_VERSION__`.

If the project sets nothing, set the standard its code was written for. Raising it is a change of its own.

```cmake
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
```

Without `REQUIRED`, CMake quietly takes an older standard if the compiler lacks this one. Leave `EXTENSIONS` as it is in a project that uses GNU extensions.

## Old C code with GCC 15 (C23)

- `int f();` now means that `f` takes no arguments. Write the real parameters.
- `bool`, `true`, `false`, `nullptr` and `thread_local` are keywords. `typedef int bool;` fails: include `<stdbool.h>`, or build with `-std=gnu17`.
- `{0}` on a union sets only the first member to zero. Use `{}` in C23, or `memset`.

## Old C++ code

- **GCC 15:** some standard headers no longer include `<cstdint>`. If `uint32_t` is unknown, include it yourself.
- **GCC 16 (C++20 by default):** `u8"text"` is made of `char8_t`, no longer `char`. Comparing with an own `operator==` or `operator!=` can become ambiguous. Reading with `>>` into a `char*` is gone; an array still works.
- An old Autoconf script can add `-std=gnu++11` by itself. Look at the real command line.

If only the default changed and nobody asked for a new standard, naming the old one in the build is an honest fix. Say that you did it.

## CMake

- CMake 4 refuses a project that asks for compatibility with a version below 3.5. Raise `cmake_minimum_required` in the project. For code of others, pass `-DCMAKE_POLICY_VERSION_MINIMUM=3.5`.
- Set flags on targets (`target_compile_options`, `target_link_libraries`), not for everything.
- `compile_commands.json`, from `-DCMAKE_EXPORT_COMPILE_COMMANDS=ON`, shows the flags that each file really gets.

## Helpers and where they start

| Need | From |
|---|---|
| `ckd_add`, `ckd_sub`, `ckd_mul` | C23: GCC 14, Clang 18. Before: `__builtin_mul_overflow` and its family |
| `std::span`, `std::in_range`, `std::cmp_less` | C++20 |
| `std::expected`, `std::print` | C++23 |

Having the standard switched on does not mean that the library has the function. Compile a small file that uses it before you build on it.
