# Async Rust

Examples use Tokio. Look up the version in `Cargo.lock`.

## Locks and `.await`

A guard from `std::sync::Mutex` that lives across `.await` can block the thread that the lock's owner needs. Clippy warns with `await_holding_lock`. Limit the guard with a block:

```rust
let next = {
    let mut state = shared.lock().unwrap();
    state.take_next()
}; // guard dropped here
send(next).await?;
```

- `drop(guard)` before the `.await` is right too, but the compiler may still count the guard as part of the future and refuse to spawn it. The block avoids that.
- The standard `Mutex` is the normal choice for plain data, in async code as well. Take Tokio's only when the lock really has to stay held during an `.await`, for example around one connection.
- `match lock.lock().unwrap().kind() { ... }` keeps the guard until the whole `match` ends. Bind the value with `let` first.

## Blocking work

- Short blocking calls: `spawn_blocking`. Once such a task runs it cannot be aborted, and shutting the runtime down waits for it.
- Heavy computing: limit it, with a semaphore or a pool such as rayon. The blocking pool is large, and too many busy threads slow everything down.
- A loop that never waits keeps its thread. `abort` takes effect only at an `.await`.

## Cancellation

A future can be dropped at any `.await`: by `select!`, by a timeout, or because a client left. Work done before that point stays half done.

- In a `select!` inside a loop, check each branch in the Tokio docs under "cancel safety". `mpsc::Receiver::recv` is safe. `read_exact`, `read_to_end` and `write_all` are not: bytes already read or partly written are lost to you.
- If a branch is not safe, create the future once outside the loop, pin it, and poll it by reference; or move the work into its own task and wait for the handle.
- Put steps that belong together in one transaction or one spawned task.

## Tasks

- Dropping a `JoinHandle` does not stop the task. It runs on, and its panic or error is seen by nobody. Keep the handle, or use a `JoinSet`, which aborts its tasks when it is dropped.
- A panic in a task comes back as an error from the handle. Look at it.
- `let _ = some_async_fn();` runs nothing. Clippy warns with `let_underscore_future`.
- Bound your channels. An unbounded one turns a slow reader into growing memory.

## Traits

`async fn` works in traits. In a public trait the compiler warns, since callers cannot require the future to be `Send`. Write it out when callers will spawn it:

```rust
fn fetch(&self, id: u64) -> impl Future<Output = Result<Item, Error>> + Send;
```

Such a trait cannot be used as `dyn Trait`. If you need that, return a boxed future or use the crate the project already has for it.
