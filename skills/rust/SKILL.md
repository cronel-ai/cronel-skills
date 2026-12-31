---
name: rust
description: Writes and reviews Rust that borrows instead of cloning, returns errors a caller can match, and does not block or deadlock in async code. Use it when you write, fix or review a Rust crate, or when the compiler pushes you towards a clone, an unwrap or an unsafe block.
license: MIT
metadata:
  version: "1.1"
---

# Rust

The compiler checks memory. It does not check needless copies, panics, blocked threads or a wrong reason for `unsafe`. Those are yours.

1. **Read `Cargo.toml` first:** `edition`, `rust-version`, `[lints]`, and whether this is a library or a program. With edition 2024, or before you move to it, read `references/edition-2024.md`: values are dropped at other times. Do not use an API newer than `rust-version`.
2. **When the borrow checker complains, look at the shape before you clone.** Often one of these is enough:
   - end the borrow earlier, with a smaller block or by copying out the one field you need;
   - take `&str`, `&[T]` or `&Path` as the parameter; take the owned value when you store it;
   - move a value out of a field with `std::mem::take`.

   Clippy will not catch a needless clone for you: `redundant_clone` is off by default.
3. **Library errors are an enum; program errors carry context.** A caller of a library must be able to match on the case. Mark the enum `#[non_exhaustive]` and keep the cause in `source()`. Keep error types of dependencies out of your public API.
4. **No panic on input.** In library code, indexing, slicing a `str` at a byte offset, `unwrap`, integer division and `as` casts that cut a number are all places where input can end the program or change a value. `a + b` that is too large panics in a debug build and wraps silently in a release build, so tests do not show it. Use `get`, `try_from` and `checked_*`. Where a panic is right, use `expect` with the reason.
5. **In async code, ask of every call: can this block?** File access through `std`, heavy computing and a blocking client stop other tasks on that thread. A lock held across `.await` can deadlock. See `references/async.md`.
6. **Flush what you buffer.** Dropping a `BufWriter` throws away the error of the last write: call `flush()?` first.
7. **Each `unsafe` block gets a `// SAFETY:` comment** that names the rule and why it holds here. Keep the fields it relies on private. Run its tests under Miri if the project has it.

Then run what the project's CI runs. Without one:

```
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --all-features
```

If features exclude each other, run each set instead of `--all-features`. To silence a lint, use `#[expect(lint, reason = "...")]`: it warns once the reason is gone.

Done when the checks pass without a new `allow`, and you can explain every new `clone`, `unwrap` and `unsafe`.
