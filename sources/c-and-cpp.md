| Claim | Source | Version | Checked |
|---|---|---|---|
| Growing a vector invalidates references, pointers and iterators | https://eel.is/c++draft/vector.modifiers | working draft | 2026-12-31 |
| `ckd_mul` in `<stdckdint.h>` | https://gcc.gnu.org/gcc-14/changes.html; compiled with Apple clang 17 | GCC 14 | 2026-12-31 |
| Undefined behaviour is reported and the program goes on, unless `-fno-sanitize-recover=all` | https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html; tried with Apple clang 17 (exit 0 without, 134 with) | current | 2026-12-31 |
| `address` and `thread` cannot be combined | https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html; tried with Apple clang 17 | current | 2026-12-31 |
| `memory` needs all code built with it | https://clang.llvm.org/docs/MemorySanitizer.html; refused by Apple clang 17 on a Mac | current | 2026-12-31 |
| Leak detection is part of `address` and on by default on Linux | https://clang.llvm.org/docs/AddressSanitizer.html | current | 2026-12-31 |
| `address` and `thread` builds from Xcode 26.3 and older hang or crash on macOS 26.4 and later | https://developer.apple.com/documentation/xcode-release-notes/xcode-26_4-release-notes; seen with Xcode 26.1.1 on macOS 26.6.2 | Xcode 26.4 | 2026-12-31 |
| `leaks -atExit -- command` | Manual page of `leaks` on macOS 26 | macOS 26 | 2026-12-31 |
| A run without tests counts as success unless `--no-tests=error` | https://cmake.org/cmake/help/latest/manual/ctest.1.html | CMake 4.5 | 2026-12-31 |
| Default standards of GCC 14 and 15 | https://gcc.gnu.org/onlinedocs/gcc-14.1.0/gcc/Standards.html, https://gcc.gnu.org/onlinedocs/gcc-15.1.0/gcc/Standards.html | 14, 15 | 2026-12-31 |
| Default standard of GCC 16, and what breaks | https://gcc.gnu.org/gcc-16/porting_to.html | 16 | 2026-12-31 |
| Default standards of Clang | https://github.com/llvm/llvm-project/blob/llvmorg-23.1.8/clang/lib/Basic/LangStandards.cpp | 23.1.8 | 2026-12-31 |
| Default standards of Apple clang 17 | Printed by the compiler | Xcode 26.1.1 | 2026-12-31 |
| C23 changes, `<cstdint>` | https://gcc.gnu.org/gcc-15/porting_to.html | 15 | 2026-12-31 |
| `{0}` on a union | https://gcc.gnu.org/gcc-15/changes.html | 15 | 2026-12-31 |
| `CXX_STANDARD` falls back without `CXX_STANDARD_REQUIRED` | https://cmake.org/cmake/help/latest/prop_tgt/CXX_STANDARD.html | CMake 4.5 | 2026-12-31 |
| Compatibility below 3.5 removed | https://cmake.org/cmake/help/latest/release/4.0.html | CMake 4.0 | 2026-12-31 |
| `CMAKE_POLICY_VERSION_MINIMUM` | https://cmake.org/cmake/help/latest/variable/CMAKE_POLICY_VERSION_MINIMUM.html | CMake 4.0 | 2026-12-31 |
| Hardening mode `FAST` of libc++ | https://libcxx.llvm.org/Hardening.html; tried with Apple clang 17 | current | 2026-12-31 |
| `_GLIBCXX_ASSERTIONS` | https://gcc.gnu.org/onlinedocs/libstdc++/manual/using_macros.html | current | 2026-12-31 |
| `_FORTIFY_SOURCE=3`, stack protector, `-Werror` | https://best.openssf.org/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.html | 2026-08-20 | 2026-12-31 |
| `-fhardened` | https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html | GCC 14 | 2026-12-31 |
| `-Wlifetime-safety` | https://releases.llvm.org/23.1.0/tools/clang/docs/LifetimeSafety.html | Clang 23 | 2026-12-31 |
