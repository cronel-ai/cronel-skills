| Claim | Source | Version | Checked |
|---|---|---|---|
| Newest version, lowest Ruby version | https://rubygems.org/gems/rails | 8.1.4.1 | 2026-12-31 |
| Support dates | https://rubyonrails.org/maintenance | 8.0, 8.1 | 2026-12-31 |
| Steps of an upgrade, `app:update`, `new_framework_defaults` | https://guides.rubyonrails.org/upgrading_ruby_on_rails.html | 8.1 | 2026-12-31 |
| Which defaults belong to which version | https://guides.rubyonrails.org/configuring.html | 8.1 | 2026-12-31 |
| Changes of 8.0: `db:migrate` on an empty database, `Regexp.timeout`, `params.expect`, `enum` | https://guides.rubyonrails.org/8_0_release_notes.html | 8.0 | 2026-12-31 |
| Changes of 8.1: query strings, finders without order, removed parts | https://guides.rubyonrails.org/8_1_release_notes.html | 8.1 | 2026-12-31 |
| `schema.rb` sorted until 8.1.3; `update_all` and `delete_all` with `having` until 8.1.3 | https://github.com/rails/rails/blob/v8.1.4.1/activerecord/CHANGELOG.md, and `schema_dumper.rb` in v8.1.3 and v8.1.4 | 8.1.4 | 2026-12-31 |
| `render json:` without escaping | https://github.com/rails/rails/blob/v8.1.4.1/actionpack/CHANGELOG.md | 8.1 | 2026-12-31 |
| Waiting for the commit; separate database of Solid Queue; `async` adapter; continuations | https://guides.rubyonrails.org/active_job_basics.html | 8.1 | 2026-12-31 |
| The global job setting is dropped without an error in 8.1 | https://github.com/rails/rails/blob/v8.1.4.1/activejob/lib/active_job/railtie.rb, compared with v8.0.0 | 8.1 | 2026-12-31 |
| `perform_all_later` waits only since 8.1.2; Sidekiq adapter deprecated | https://github.com/rails/rails/blob/v8.1.4.1/activejob/CHANGELOG.md | 8.1.2 | 2026-12-31 |
| `retry_on`, `:polynomially_longer` | https://github.com/rails/rails/blob/v8.1.4.1/activejob/lib/active_job/exceptions.rb | 8.1 | 2026-12-31 |
| Mails have a job class of their own | https://github.com/rails/rails/blob/v8.1.4.1/actionmailer/lib/action_mailer/mail_delivery_job.rb | 8.1 | 2026-12-31 |
| Solid Queue: no retries of its own, 5 seconds at shutdown, killed workers, `duration` | https://github.com/rails/solid_queue | 1.7 | 2026-12-31 |
| Sidekiq retries by itself | https://github.com/sidekiq/sidekiq/wiki/Error-Handling | wiki | 2026-12-31 |
| Callbacks: same method name, calls that skip them | https://guides.rubyonrails.org/active_record_callbacks.html | 8.1 | 2026-12-31 |
| `save` gives `false`, `create` gives the object; uniqueness needs an index | https://guides.rubyonrails.org/active_record_validations.html | 8.1 | 2026-12-31 |
| `find_or_create_by` is not atomic; `strict_loading` | https://guides.rubyonrails.org/active_record_querying.html | 8.1 | 2026-12-31 |
| Records through the user | https://guides.rubyonrails.org/security.html | 8.1 | 2026-12-31 |
| Concurrent index | https://guides.rubyonrails.org/active_record_migrations.html | 8.1 | 2026-12-31 |
| Ruby 4.0: `Net::HTTP`, `open` with a pipe, `cgi`, `SortedSet`, leading operators | https://github.com/ruby/ruby/blob/v4.0.0/NEWS.md | 4.0 | 2026-12-31 |
| Ruby 4.1: sorting, `resolv`, settings of the garbage collector | https://github.com/ruby/ruby/blob/v4.1.0/NEWS.md | 4.1 | 2026-12-31 |

The 8.1 upgrade guide still says that the columns in `schema.rb` are sorted. The changelog and the code of 8.1.4 say that this was taken back; we follow the code.
