| Claim | Source | Version | Checked |
|---|---|---|---|
| Newest stable version; what each version added (`#[expect]` 1.81, async closures 1.85, let chains 1.88, `build.warnings` 1.97, `std::i32` deprecated 1.99, Cargo lints and minimum publish age 1.100) | https://github.com/rust-lang/rust/blob/master/RELEASES.md | 1.101.0 | 2026-12-31 |
| Newest edition is 2024; changes per edition | https://doc.rust-lang.org/edition-guide/rust-2024/index.html | 2024 | 2026-12-31 |
| `if let` temporaries are dropped before `else`; `match` keeps them | https://doc.rust-lang.org/edition-guide/rust-2024/temporary-if-let-scope.html, https://doc.rust-lang.org/reference/destructors.html | 2024 | 2026-12-31 |
| Tail expression temporaries are dropped before locals | https://doc.rust-lang.org/edition-guide/rust-2024/temporary-tail-expr-scope.html | 2024 | 2026-12-31 |
| Migration steps; doc tests, macros and generated code are left | https://doc.rust-lang.org/edition-guide/editions/transitioning-an-existing-project-to-a-new-edition.html | current | 2026-12-31 |
| `set_var` is unsafe and why | https://doc.rust-lang.org/std/env/fn.set_var.html | 1.101 | 2026-12-31 |
| `global-min-publish-age`, `incompatible-publish-age`, `build.warnings` | https://doc.rust-lang.org/cargo/reference/config.html | 1.101 | 2026-12-31 |
| Which clippy lints are on by default (`await_holding_lock`, `let_underscore_future`) and off (`redundant_clone`) | https://rust-lang.github.io/rust-clippy/stable/index.html | 1.101 | 2026-12-31 |
| Std `Mutex` for data, Tokio `Mutex` to hold across `.await` | https://docs.rs/tokio/latest/tokio/sync/struct.Mutex.html | 1.x | 2026-12-31 |
| A guard dropped by hand may still make the future not `Send` | https://tokio.rs/tokio/tutorial/shared-state | 1.x | 2026-12-31 |
| `spawn_blocking` cannot be aborted once started; limit computing | https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html | 1.x | 2026-12-31 |
| Which calls are cancel safe | https://docs.rs/tokio/latest/tokio/macro.select.html | 1.x | 2026-12-31 |
| Dropped `JoinHandle` detaches, dropped `JoinSet` aborts, panic comes back as an error | https://docs.rs/tokio/latest/tokio/task/index.html, https://docs.rs/tokio/latest/tokio/task/struct.JoinSet.html | 1.x | 2026-12-31 |
| `async_fn_in_trait` warning | https://doc.rust-lang.org/rustc/lints/listing/warn-by-default.html | 1.101 | 2026-12-31 |
| Unsafe code relies on the privacy of its module | https://doc.rust-lang.org/nomicon/working-with-unsafe.html | current | 2026-12-31 |
| What Miri finds | https://github.com/rust-lang/miri | current | 2026-12-31 |
| Overflow panics in debug builds and wraps in release builds by default (`overflow-checks`) | https://doc.rust-lang.org/reference/expressions/operator-expr.html#overflow, https://doc.rust-lang.org/cargo/reference/profiles.html | 1.101 | 2026-12-31 |
| Dropping a `BufWriter` ignores write errors | https://doc.rust-lang.org/std/io/struct.BufWriter.html | 1.101 | 2026-12-31 |
