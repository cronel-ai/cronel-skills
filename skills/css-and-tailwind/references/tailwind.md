# Tailwind

Checked with Tailwind 4.3 (December 2026). Version 3 lives on as 3.4 and is the right one when the project has to run in browsers older than Safari 16.4, Chrome 111 or Firefox 128.

## Same name, other look

| You want | In 3 | In 4 |
|---|---|---|
| The smallest shadow | `shadow-sm` | `shadow-xs` |
| The normal shadow | `shadow` | `shadow-sm` |
| The same step for `rounded`, `blur`, `drop-shadow`, `backdrop-blur` | `-sm`, none | `-xs`, `-sm` |
| Ring of 3 pixels | `ring`, blue | `ring-3 ring-blue-500`; `ring` is 1 pixel in the text colour |
| Hide the outline, keep it in high-contrast mode | `outline-none` | `outline-hidden`; `outline-none` now removes it for everyone |
| Light grey border | `border` | `border border-gray-200`; without a colour it takes the text colour |
| Important | `!flex` | `flex!` |
| A CSS variable | `bg-[--brand]` | `bg-(--brand)` |
| Half see-through | `bg-opacity-50` | `bg-black/50` |
| Prefix | `tw-flex` | `tw:flex` |
| Start and end | `start-0` | `inset-s-0` from 4.2 |

Copying a component from a version 3 page into a version 4 project changes its look without a warning.

## Other behaviour in 4

- `hover:` works only where a pointer can hover. Anything a person needs must not depend on it.
- `transition-[transform]` no longer moves `scale-*`, `rotate-*` and `translate-*`; name them, `transition-[scale,opacity]`. `transform-none` does not reset them either; use `scale-none`.
- Stacked variants are read from left to right.
- Buttons show the arrow, no longer the hand. `<dialog>` is no longer in the middle; give it `m-auto`.
- The `hidden` attribute wins over `flex` and `block`.
- Sass, Less and Stylus do not work together with it.

## Settings in 4

```css
@import "tailwindcss";                 /* not @tailwind base; … */
@source "../node_modules/@acme/ui";    /* a library whose classes you use */
@theme { --color-brand: oklch(0.6 0.2 250); }          /* makes bg-brand, text-brand … */
@custom-variant dark (&:where(.dark, .dark *));        /* a switch instead of the system setting */
@utility card { padding: 1rem; }                       /* works with hover:, md: … */
```

- `tailwind.config.js` is ignored until the CSS says `@config "../tailwind.config.js"`. `safelist`, `corePlugins` and `separator` no longer count; for the first use `@source inline("…")`.
- A theme value that points to another variable needs `@theme inline`. Otherwise a dark theme set further down keeps the light colour.
- A class in `@layer components` gets no variants any more. That is what `@utility` is for.
- `<style>` in Vue, Svelte and Astro, and CSS modules, do not know your theme. Write `@reference "../app.css";` on top, or use `var(--color-brand)` directly.
- The build plugin is a package of its own: `@tailwindcss/vite`, `@tailwindcss/postcss` or `@tailwindcss/cli`. With Vite you need no PostCSS file.

## A class is missing

1. Is the name put together from pieces? Write it out, or keep a table from value to full class name.
2. Is the file scanned? Everything in `.gitignore` and `node_modules` is left out. The search begins in the folder where the build was started; in a monorepo write `@import "tailwindcss" source("../src");`.
3. Is the class there and loses? Two classes for the same property are decided by the order in the made CSS, not in the attribute. Merge them with `tailwind-merge`: version 3 is for Tailwind 4, version 2.6 for Tailwind 3.

## Moving from 3 to 4

Ask first. Start with a clean working tree and take pictures of the main screens. The official tool is `npx @tailwindcss/upgrade`; it downloads itself, so ask before you run it. Look by hand at class names put together from pieces and at names inside other packages. Compare the pictures afterwards: borders, rings, shadows and dialogs show the misses first.
