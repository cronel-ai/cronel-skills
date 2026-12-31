---
name: css-and-tailwind
description: Finds out why a CSS rule does nothing, writes Tailwind classes for the installed version and knows which new CSS runs in every browser today. Use it when a style has no effect, a class is missing after the build, something sticks out or hides behind something else, or you write, theme or upgrade Tailwind.
license: MIT
metadata:
  version: "1.0"
---

# CSS and Tailwind

CSS never reports an error. A rule that lost, a class that was never made and a typing mistake all look the same: nothing happens. So find the reason in the browser before you add another rule.

1. **Follow the project's way of styling:** its classes, its tokens, its files. With Tailwind, look at the version in `node_modules/tailwindcss/package.json`. Versions 3 and 4 give some class names another look. Before you change its settings, theme or version, read `references/tailwind.md`.
2. **Write Tailwind classes out in full.** It searches the files as text and never runs them:
   ```jsx
   <p className={`text-${tone}-600`}>                                  // wrong: the class is never made
   <p className={tone === "bad" ? "text-red-600" : "text-green-600"}>  // right
   ```
3. **Look at the computed value.** Is the rule there and crossed out, or not there at all? Do not answer with `!important` or a higher `z-index`. The reasons people miss:

   | You see | Look for |
   |---|---|
   | A rule in `@layer` loses to a weaker one | Styles outside every layer win over all layers |
   | A colour falls back to black or to the parent's | A `var()` with a wrong name or value; the earlier line does not step in |
   | `z-index: 9999` stays below | An ancestor with `transform`, `opacity`, `filter` or `container-type`. Use `<dialog>` or `popover`, which lie above everything |
   | `position: fixed` moves along | An ancestor with `transform` or `filter` |
   | `position: sticky` does not stick | An ancestor with `overflow: hidden`; `clip` cuts without this. Or no `top` |
   | Long text pushes the layout wide | A flex or grid child needs `min-width: 0` |
   | A box shrinks to nothing | `container-type: inline-size` on something as wide as its content |
   | The bottom is cut off on phones | `100vh`; use `100dvh` or `100svh` |
4. **Do not judge browser support from memory.** Since 2026 these run in the newest Chrome, Safari and Firefox: anchor positioning, `@scope`, `field-sizing`, `text-box`, scroll-driven animation, `@view-transition` between pages. Not in all: `interpolate-size`, `text-wrap: pretty`, `if()`, `@function`, `appearance: base-select`, `line-clamp` without its prefix. Compare with the browsers the project promises. Where one lacks it, the page has to work without.
5. **Try it with what people bring:** 320 pixels wide, a word that does not break, twice the text size, the dark theme, an empty and a full list.

Done when the production build shows the same as the development page, nothing scrolls sideways at 320 pixels, and you can name the reason the old rule failed.
