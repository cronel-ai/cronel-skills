---
name: c-and-cpp
description: Writes and reviews C and C++ with attention to ownership, sizes that come from input, errors on every path and tests that run under sanitizers. Use it when you change C or C++ code or its build, when a program crashes, corrupts memory or works only without optimisation, or when a new compiler rejects old code.
license: MIT
metadata:
  version: "1.0"
---

# C and C++

A C or C++ program can pass its tests and still be wrong, because undefined behaviour often looks like success.

1. **Read the build first:** the standard that is set, the compilers it supports, the warnings, and how this code reports errors (return codes, exceptions, a result type). Use its own containers and helpers, and do not bring in exceptions or a new standard. **Before you set or raise a standard, or when a new compiler rejects old code, read `references/compilers.md`.**
2. **For each pointer, reference and view, say who owns the memory and what ends its life.** Two that are often missed:
   ```cpp
   Item& first = items[0];
   items.push_back(next);            // may move the storage: first now dangles

   std::string_view name = make_name();   // the string dies at the end of this line
   std::string name = make_name();        // owns its text
   ```
   Store a view in an object only if the owner clearly lives longer.
3. **Check a number from outside before you calculate with it.**
   ```c
   char *p = malloc(count * size);        /* can wrap around: a small block, a big write */

   size_t bytes;
   if (ckd_mul(&bytes, count, size)) return -1;     /* C23, <stdckdint.h> */
   char *p = malloc(bytes);
   if (!p) return -1;
   ```
   A check after a signed overflow is too late: the compiler may remove it.
4. **Release on every path, also the one that fails.** In C++ let an object own it: a container, `std::unique_ptr`, a lock guard. In C use one clean-up label at the end, with every pointer `NULL` at the start.
5. **Run the tests under sanitizers** (GCC and Clang), in a build folder of their own:
   ```
   -g -O1 -fno-omit-frame-pointer -fsanitize=address,undefined -fno-sanitize-recover=all
   ```
   Without the last flag, undefined behaviour is printed and the program still ends with success. For threads, make a second build with `-fsanitize=thread`. **Before you set this up, or when a sanitizer build hangs or reports nothing, read `references/checks.md`.**
6. **Make sure that tests ran:** `ctest --test-dir build --output-on-failure --no-tests=error`. Without the last flag, a run that finds no tests counts as passed.
7. **Fix the cause of a warning.** A cast that only silences it hides the bug.

Stop and ask before you change a public header or the layout of a struct that other programs use or that is written to a file.

Done when the normal build has no new warnings, the tests pass in both builds, and a bug you fixed has a test that failed before.
