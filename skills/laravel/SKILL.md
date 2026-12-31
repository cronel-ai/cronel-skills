---
name: laravel
description: Writes and upgrades Laravel code for the installed version, with checked input, permission checks on every record, no query per row and queued jobs that see the saved data. Use it when you add or change a Laravel route, model, migration, job or schedule, or when you move an app to a newer Laravel.
license: MIT
metadata:
  version: "1.0"
---

# Laravel

Most Laravel mistakes raise no error: the job runs too early, the event does not fire, the config value is null only in production.

1. **Look at the version first:** `laravel/framework` and PHP in `composer.lock`. Then look whether `app/Http/Kernel.php` exists. If it does, the app keeps the older layout and middleware belongs there; if not, in `bootstrap/app.php`. Do not mix the two. **Before an upgrade, and before you touch middleware, cache, sessions or a column change, read `references/versions.md`.**
2. **Save only what was validated:** `$request->validated()`, never `$request->all()`. An `array` rule without keys and without rules for its children lets every key through; write `array:name,email`. An empty input arrives as `null`, so an optional field needs `nullable`.
3. **Check the owner on every record.** Route model binding finds any row by its id.
   ```php
   public function update(UpdateInvoiceRequest $request, Invoice $invoice)
   {
       Gate::authorize('update', $invoice);   // without this, any user changes any invoice
       $invoice->update($request->validated());
   }
   ```
   For `/users/{user}/posts/{post}` add `->scopeBindings()`, or the post may belong to someone else.
4. **Make a query per row visible.** Load relations with `with()`. If the project agrees, put `Model::preventLazyLoading(! $this->app->isProduction())` in `AppServiceProvider::boot`.
5. **Mass changes are silent.** `Invoice::where(...)->update()` and `->delete()` fire no model events, so observers, search indexes and logs miss them.
6. **Jobs start after the commit:** `SendInvoice::dispatch($invoice)->afterCommit()`. The default is to send at once, and a fast worker then does not find the row. A job runs once unless you set tries, and may still run twice. **Before you write a job or a schedule, read `references/queues-and-schedules.md`.**
7. **`env()` belongs only in `config/*.php`.** After `config:cache` it no longer reads `.env` anywhere else. Use `config('services.x.key')`.
8. **`Http::get()` does not throw on a 404 or 500.** Add `->throw()` or check `successful()`, and set `timeout()`.
9. **Read a migration's SQL** with `php artisan migrate --pretend` before it runs on real data.

## Tests

- One request as another user, which must be refused.
- Tests switch CSRF protection off. A new form or webhook needs one real request.
- `RefreshDatabase` wraps each test in a transaction and does not clean what other tests left.

Done when the tests pass, the changed routes refuse another user's record, and long-running workers are restarted by the deploy (`php artisan queue:restart`).
