---
name: rails
description: Writes and upgrades Ruby on Rails code for the installed version, with records found through their owner, failed saves that are noticed, jobs that start after the commit and safe migrations. Use it when you add or change a Rails model, controller, migration or job, or when you raise the version of Rails or Ruby.
license: MIT
metadata:
  version: "1.0"
---

# Ruby on Rails

Rails reads like plain English, and that hides what it leaves out: a save that failed, a callback that did not run, a job that was too early.

1. **Look at the versions:** `rails` and `ruby` in `Gemfile.lock`, and `config.load_defaults` in `config/application.rb`. An app can run Rails 8.1 with the defaults of 7.0, so new behaviour from an article may be off here. **Before you raise Rails or Ruby, read `references/versions.md`.**
2. **Find records through their owner,** and take input with a fixed list of fields:
   ```ruby
   Invoice.find(params[:id])                          # wrong: anybody's invoice
   invoice = current_user.invoices.find(params[:id])
   invoice.update(params.expect(invoice: [:note, :due_on]))   # 8.0; before: require and permit
   ```
3. **Notice a failed save.** `save` and `update` give `false`, and `create` gives an object that was not stored. Use the result in an `if`. Everywhere else, above all in jobs and transactions, use the variant that ends in an exclamation mark; it raises an error.
4. **A uniqueness validation does not hold** when two requests come together. Add a unique index, and expect `ActiveRecord::RecordNotUnique`. `find_or_create_by` needs that index as well.
5. **Know which calls skip callbacks and validations:** `update_all`, `delete_all`, `update_columns`, `insert_all`, `upsert_all`. Use them on purpose.
6. **Two callbacks with one method name are one.** With `after_create_commit :sync` and `after_update_commit :sync`, only the last counts. Write `after_save_commit :sync`.
7. **Load relations before a loop** with `includes`. `strict_loading` on the query makes a forgotten one raise an error.
8. **Mails and jobs start after the commit,** or they look for a row that is not there yet. **Before you write a job or a `deliver_later`, read `references/jobs.md`.**
9. **Migrations:** on a large PostgreSQL table, build an index with `algorithm: :concurrently`, outside of the migration's transaction. Do not use the app's models inside a migration; they change later.
10. **`raw`, `html_safe` and SQL with `#{}`** only for text that no user can touch.

Follow the app's own way for services, tests and front end. A new pattern beside the old one is worse than either.

Done when the tests pass without new deprecation warnings, a test shows that another user's record gives 404, and the migration ran forward and back.
