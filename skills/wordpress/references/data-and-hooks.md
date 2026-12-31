# WordPress data, activation and scheduled jobs

## Slashes

WordPress adds slashes to `$_GET`, `$_POST` and `$_COOKIE`, and takes them off when it saves meta values.

- Reading a request: `wp_unslash()` first, then sanitize.
- Saving JSON or anything with a backslash with `update_post_meta()` or `wp_insert_post()`: wrap it, or the JSON breaks without an error.

  ```php
  update_post_meta( $id, 'shop_config', wp_slash( wp_json_encode( $config ) ) );
  ```

- `update_option()` does not need this.

## Options

- An option may be loaded on every page. Pass `false` as the last argument for large or rarely used ones: `update_option( 'shop_log', $data, false )`. Since 6.6, WordPress itself stops loading very large ones early, unless you asked for it.
- `register_setting()` cleans nothing until you give it a `sanitize_callback`.

## Activation, update, removal

- `register_activation_hook()` belongs in the main file, not inside another hook. There it never runs.
- **It does not run when a plugin is updated.** For a new table or column, compare a stored version number on `plugins_loaded`:

  ```php
  add_action( 'plugins_loaded', function () {
      if ( get_option( 'shop_db_version' ) !== SHOP_DB_VERSION ) {
          shop_install_tables();   // dbDelta(), then update_option()
      }
  } );
  ```

- `dbDelta()` is strict about form: each column on its own line, two spaces after `PRIMARY KEY`.
- `flush_rewrite_rules()` is slow. Call it on activation, after the post type is registered, and never on each page.
- Deactivation stops jobs. Only the uninstall step deletes the user's data.

## Scheduled jobs

- The built-in cron runs only when somebody opens a page. On a quiet site, a job for 2:00 may run at 9:00. If the time matters, set a real cron job on the server that calls `wp-cron.php`, and define `DISABLE_WP_CRON`.
- Ask `wp_next_scheduled( 'shop_sync', $args )` before `wp_schedule_event()`, with exactly the same `$args`. Otherwise each page adds one more job.

## REST and AJAX

- Describe each argument with `type`, `sanitize_callback` and `validate_callback`. Do not give `'is_numeric'` as the callback: it gets three values and PHP stops with an error. Wrap it in a function.
- `wp_ajax_nopriv_...` is open to everybody. Add it only when logged-out visitors need it.
- Send a REST nonce made with `wp_create_nonce( 'wp_rest' )`. On a page that is cached for a day it has expired, and logged-in users look logged out.

## Queries

- `'posts_per_page' => -1` loads the whole site into memory. Set a number and page through.
- A `meta_query` on a large site is slow, because values are not indexed. Data that you search belongs in a taxonomy or in a table of your own.

## Shops with WooCommerce

Orders are not posts any more: since 8.2, new shops keep them in tables of their own. `get_post_meta( $order_id, ... )` can then return nothing. Use `wc_get_order( $id )`, `$order->get_meta()` and `$order->save()`.
