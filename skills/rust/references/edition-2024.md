# Edition 2024 and recent versions

Checked on 2026-12-31, when 1.101 was the newest stable version and 2024 the newest edition. Compare with `rustc --version`, and with `edition` and `rust-version` in `Cargo.toml`.

## What behaves differently in edition 2024

| Area | Change | What to do |
|---|---|---|
| `if let` | Temporaries in the condition are dropped before `else` runs | A lock taken in the condition is free in `else`. In 2021 it was still held there, which could deadlock. |
| `match` | No change: temporaries live until the `match` ends | Bind the value first if it holds a lock. |
| Last expression of a block | Its temporaries are dropped before the local variables | Code that relied on the old order may stop compiling, or drop a guard earlier. |
| `-> impl Trait` | Captures all lifetimes in scope | If the result should not borrow an argument, say so with `use<...>`. |
| `extern` blocks | Need `unsafe extern` | Mark each item inside `safe` or `unsafe`. |
| `no_mangle`, `export_name`, `link_section` | Need `#[unsafe(...)]` | |
| `std::env::set_var`, `remove_var` | Are `unsafe` | They are sound only while no other thread reads the environment. For a child process use `Command::env`. |
| References to `static mut` | Refused by default | Use an atomic, a `Mutex` or a `OnceLock`. |
| `unsafe fn` | Its body no longer counts as an unsafe block | Write the block, with its reason. |

`if let ... && let ...` chains work in edition 2024 only, from 1.88. In an older edition nest them.

## Moving a crate

Do it as its own change:

1. `cargo fix --edition` while the old edition is still set. With several feature sets or targets, run it for each, because it fixes only code that was compiled.
2. Set `edition = "2024"`, then build and test.
3. Read by hand the places where the tool kept old behaviour in an ugly form, and those that hold a lock or a guard.

The tool does not touch doc tests, and macros and generated code often need work by hand.

## Dependencies

- Edition 2024 turns on the resolver that respects `rust-version`. It may pick an older version of a dependency than you expect. That is the reason, not a broken registry.
- From 1.100, Cargo can refuse versions that were published only a short time ago. It guards against a hijacked release. The setting lives in `.cargo/config.toml`:

  ```toml
  [registry]
  global-min-publish-age = "7 days"
  ```

  If a fresh version "does not exist", look for this setting before you look for another cause. Do not switch it off to get past the error; ask.
- From 1.100, Cargo has its own lints, set under `[lints.cargo]`, among them one for unused dependencies.
- From 1.97, `build.warnings` in the Cargo configuration can turn warnings into errors without `RUSTFLAGS`, which would rebuild everything.

## Smaller changes

- `#[expect(...)]` is stable since 1.81.
- Closures can be `async` since 1.85.
- The old constants such as `std::i32::MAX` are deprecated from 1.99. Write `i32::MAX`.
