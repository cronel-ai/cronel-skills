| Claim | Source | Version | Checked |
|---|---|---|---|
| Newest version and lowest PHP version | https://api.wordpress.org/core/version-check/1.7/ | 7.2 | 2026-12-31 |
| A nonce is no permission check and lives up to a day | https://developer.wordpress.org/apis/security/nonces/ | 7.2 | 2026-12-31 |
| `is_admin()` is about the address | https://developer.wordpress.org/reference/functions/is_admin/ | 7.2 | 2026-12-31 |
| `admin_init` also runs on `admin-ajax.php` and `admin-post.php` | https://developer.wordpress.org/reference/hooks/admin_init/ | 7.2 | 2026-12-31 |
| `permission_callback`; `is_numeric` does not work as a callback | https://developer.wordpress.org/rest-api/extending-the-rest-api/adding-custom-endpoints/, https://developer.wordpress.org/reference/functions/register_rest_route/ | 7.2 | 2026-12-31 |
| Without a nonce a REST call counts as logged out | https://developer.wordpress.org/rest-api/using-the-rest-api/authentication/ | 7.2 | 2026-12-31 |
| Which escape function for which place | https://developer.wordpress.org/apis/security/escaping/ | 7.2 | 2026-12-31 |
| `prepare()`, `%i`, `LIKE` | https://developer.wordpress.org/reference/classes/wpdb/prepare/ | 7.2 | 2026-12-31 |
| Slashes: requests and meta values | https://developer.wordpress.org/reference/functions/wp_unslash/, https://developer.wordpress.org/reference/functions/update_post_meta/ | 7.2 | 2026-12-31 |
| `wp_insert_post()` takes slashes off; meta values have no index | https://github.com/WordPress/wordpress-develop/blob/7.2/src/wp-includes/post.php, https://github.com/WordPress/wordpress-develop/blob/7.2/src/wp-admin/includes/schema.php | 7.2 | 2026-12-31 |
| Large options are not loaded early since 6.6 | https://make.wordpress.org/core/2024/06/18/options-api-disabling-autoload-for-large-options/ | 6.6 | 2026-12-31 |
| `sanitize_callback` is empty by default | https://developer.wordpress.org/reference/functions/register_setting/ | 7.2 | 2026-12-31 |
| Activation hook: main file, not inside another hook | https://developer.wordpress.org/reference/functions/register_activation_hook/ | 7.2 | 2026-12-31 |
| Not called on an update; rules of `dbDelta()` | https://developer.wordpress.org/plugins/creating-tables-with-plugins/ | 7.2 | 2026-12-31 |
| Rewrite rules only on activation | https://developer.wordpress.org/reference/functions/flush_rewrite_rules/ | 7.2 | 2026-12-31 |
| Cron runs on page load; a real cron job | https://developer.wordpress.org/plugins/cron/, https://developer.wordpress.org/plugins/cron/hooking-wp-cron-into-the-system-task-scheduler/ | 7.2 | 2026-12-31 |
| Arguments must match exactly | https://developer.wordpress.org/reference/functions/wp_schedule_event/ | 7.2 | 2026-12-31 |
| `wp_ajax_nopriv_` | https://developer.wordpress.org/reference/hooks/wp_ajax_nopriv_action/ | 7.2 | 2026-12-31 |
| Orders in their own tables | https://developer.woocommerce.com/docs/features/high-performance-order-storage/ | WooCommerce 8.2 | 2026-12-31 |
| Editor always in an iframe | https://make.wordpress.org/core/2026/08/03/iframed-editor-changes-in-wordpress-7-1/ | 7.1 | 2026-12-31 |
| Styles of the admin page do not reach the editor's content | https://make.wordpress.org/core/2021/06/29/blocks-in-an-iframed-template-editor/ | 5.8 | 2026-12-31 |
| Blocks only in PHP | https://make.wordpress.org/core/2026/03/03/php-only-block-registration/ | 7.0 | 2026-12-31 |
| `deprecated` versions of a block | https://developer.wordpress.org/block-editor/reference-guides/block-api/block-deprecation/ | 7.2 | 2026-12-31 |
| Deprecated components | https://make.wordpress.org/core/2026/11/10/editor-components-updates-in-wordpress-7-2/ | 7.2 | 2026-12-31 |
| REST: revisions and comments | https://make.wordpress.org/core/2026/11/17/rest-api-changes-in-wordpress-7-2/ | 7.2 | 2026-12-31 |
| Translations before `init` | https://make.wordpress.org/core/2024/10/21/i18n-improvements-6-7/ | 6.7 | 2026-12-31 |
| `WP_DEBUG` on `local`; application passwords | https://make.wordpress.org/core/2026/11/19/miscellaneous-developer-changes-in-wordpress-7-2/ | 7.2 | 2026-12-31 |
| jQuery Migrate 3.6, plan for jQuery 4 | https://make.wordpress.org/core/2026/11/17/preparing-for-jquery-4-with-wordpress-7-2/ | 7.2 | 2026-12-31 |
| Secrets API was withdrawn | https://make.wordpress.org/core/2026/11/11/the-secrets-api-in-wordpress-7-2/, and it is not in the 7.2 branch of https://github.com/WordPress/wordpress-develop | 7.2 | 2026-12-31 |

The opening sentence about where most holes sit, and the steps for a site that an update broke, are our own judgement.
