# What changed in WordPress 6.6 to 7.2

Newest: 7.2, which needs PHP 7.4 or later. A plugin for the public has to work on the oldest version it names, so ask `function_exists()` before you use something new.

## The editor and blocks

- **7.1: the post editor always runs in an iframe,** whatever `apiVersion` a block has. Code that uses the global `document` or `window` looks at the wrong page and finds nothing.

  ```js
  document.querySelector(".shop-box");                 // wrong: the admin page
  ref.current.ownerDocument.querySelector(".shop-box"); // the editor's page
  ```

  Add listeners with `useRefEffect`. Styles for the block must be listed in `block.json`; styles added only to the admin page do not reach it.
- **7.0: a block without JavaScript.** Use `register_block_type()` with `'supports' => array( 'autoRegister' => true )` and a `render_callback`. The editor makes simple controls for text, numbers, booleans and fixed choices. Good for a small block; nothing to build.
- Changing the HTML that a block's `save()` gives makes old posts show "invalid content". Keep the old version in `deprecated`, or render in PHP.
- 7.2 marks several parts of `@wordpress/components` as deprecated. Look in the browser's console after an update.

## REST

- **7.2: revisions and autosaves** return only meta that is registered with `revisions_enabled`. If a key is missing there, register it that way or add it with `wp_post_revision_meta_keys`.
- **7.2: comments.** The `status` value of the comments route is a list now. A filter that compares it with a text no longer matches.

## Start-up

- **6.7: translations.** A call to `__()` before `init` gives a notice. Move it into a function that runs on `init` or later. A common case is a text in a constant or a class property.
- **7.2: `WP_DEBUG` is on** by default when the environment type is `local`. New notices there are old problems that nobody saw.

## Logins

- **7.2: application passwords.** WordPress sends the user a mail when one is made. The hooks around it get values without slashes now, so take out an extra `wp_unslash()`.

## jQuery

7.2 brings jQuery Migrate 3.6, which warns about what jQuery 4 will drop. jQuery 4 is planned for 7.3 at the earliest. Fix the warnings now, and prefer plain JavaScript for new code.

## Not there

A Secrets API was announced for 7.2 and taken out before the release. Do not use it because an article mentions it. Keep keys in `wp-config.php` or in the environment, not in an option that every administrator can read.

## After an update that broke the site

1. Read the PHP error log and the browser's console before you change anything.
2. Find the plugin with a copy of the site: switch plugins off by halves.
3. Look into the dev notes of that version for the function that is named in the error.
4. Do not go back to an old WordPress for longer than needed. Security fixes stop there.
