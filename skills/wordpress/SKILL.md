---
name: wordpress
description: Writes WordPress plugins, themes and blocks that check the user's right and not only the nonce, clean input, escape output and survive an update of WordPress. Use it when you change a plugin, theme, block, REST route or admin page of a WordPress site, or when one broke after an update.
license: MIT
metadata:
  version: "1.0"
---

# WordPress

Every public site is attacked by scripts, and most holes sit in small plugin functions that forgot one check. Do these checks every time, also in a quick fix.

1. **Find out what you may change.** Never edit WordPress itself, or a plugin or theme that somebody else updates: the next update deletes your work. Use a hook, a child theme or a small plugin. Read `Requires PHP` and `Requires at least` in the header, and the WordPress version of the live site. **Before you touch a block, the editor or a REST client, read `references/changes.md`.**
2. **For each request that changes something, three checks:**
   ```php
   check_admin_referer( 'shop_save_' . $id );               // the request comes from our page
   if ( ! current_user_can( 'edit_post', $id ) ) {          // this user may do it
       wp_die( 'Not allowed', 403 );
   }
   $title = sanitize_text_field( wp_unslash( $_POST['title'] ?? '' ) );
   ```
   A nonce does not show who may do it. `is_admin()` only says that this is an admin address, not that the user is an administrator. `admin_init` also runs for visitors, through `admin-ajax.php` and `admin-post.php`.
3. **REST routes:** `permission_callback` decides. Give a function with `current_user_can()`; `__return_true` only for what the whole world may read. A browser call without the `X-WP-Nonce` header counts as logged out.
4. **Escape where you print, by place:** `esc_html()`, `esc_attr()`, `esc_url()`, and `wp_kses_post()` for wanted HTML. Do it also for values from your own database.
5. **SQL with values goes through `$wpdb->prepare()`.** Placeholders have no quotes: `WHERE email = %s`. Column names use `%i`. For `LIKE`, pass `'%' . $wpdb->esc_like( $term ) . '%'` as the value.
6. **Your own prefix** on every function, option, hook and table, or a namespace.
7. **Before you save data, plan a job or add a table, read `references/data-and-hooks.md`.** Slashes, activation and the built-in cron behave differently from what you expect.
8. **Load scripts with `wp_enqueue_script()`,** only on the pages that need them, and keep the jQuery that WordPress brings.

## Stop and ask

- The live site is the only copy. Ask for a staging site and a backup before you write to it.
- A plugin asks for a rule such as "everybody may upload".

Done when the change works with `WP_DEBUG` on and an empty log, and a logged-out visitor and a subscriber are both refused where they should be.
