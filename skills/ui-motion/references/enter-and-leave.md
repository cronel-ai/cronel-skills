# Appearing, disappearing, folding, changing the page

Look at which browsers the project supports. The dates below say since when all main browsers have a feature. Where one is missing, the change simply happens without movement, so none of this needs a fallback library.

## Popover and dialog

An element that comes from `display: none` has no earlier style to start from, so a plain transition does nothing. `@starting-style` gives it one, and `allow-discrete` keeps it visible until it has left (both since August 2024).

```css
.hint {
  opacity: 0;
  translate: 0 -8px;
  transition: opacity .15s, translate .15s,
    display .15s allow-discrete, overlay .15s allow-discrete;
}
.hint:popover-open { opacity: 1; translate: 0 0; }

@starting-style {
  .hint:popover-open { opacity: 0; translate: 0 -8px; }
}
```

- **Order matters.** `@starting-style` adds no weight. Written above the open rule, it loses and the element appears at once.
- `overlay` keeps it above the page while it leaves. Only Chrome and Edge know it; the others ignore it.
- For a `<dialog>` use `[open]`, and the same three parts for `::backdrop`.

## Something that stays in the page

```css
.menu { opacity: 0; visibility: hidden; transition: opacity .15s, visibility .15s; }
.menu.open { opacity: 1; visibility: visible; }
```

It can take focus from the start and is out of reach once it has closed.

## Folding to an unknown height

```css
.fold { max-height: 0; transition: max-height .3s; }     /* wrong */
.fold.open { max-height: 1000px; }

.fold {
  display: grid; grid-template-rows: 0fr; visibility: hidden;
  transition: grid-template-rows .2s, visibility .2s;
}
.fold > * { min-height: 0; overflow: hidden; }
.fold.open { grid-template-rows: 1fr; visibility: visible; }
```

The first one runs over 1000 pixels, whatever the content needs. With 80 pixels of content, nothing moves for most of the time when it closes. The second still lays out the page on each frame; that is fine for one panel, not for fifty rows. `interpolate-size` is shorter, but only Chrome and Edge have it.

## React removes it at once

When the condition becomes false, the element is gone and nothing can animate. The part that decides has to stay.

```jsx
{open && <AnimatePresence><Panel /></AnimatePresence>}        // wrong: goes away together with it
<AnimatePresence>{open && <Panel key="panel" />}</AnimatePresence>   // right
```

`Panel` needs a `motion` element with `exit`. Each direct child needs its own stable `key`; an index as key animates the wrong row. For simple cases React 19.3 has `<ViewTransition>` built in.

**With the Motion library,** look at the installed version:

- The package is `motion`, imported from `motion/react`. `framer-motion` is its old name. Do not install both.
- Before 14.2, `x`, `y` and `scale` ran on the main thread, and people wrote whole `transform` strings to avoid that. From 14.2 on, the short form is just as good.
- `reducedMotion="user"` stops movement and layout animations and keeps fades.

## Changing the page or a whole view

```js
const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
if (calm || !document.startViewTransition) update();
else document.startViewTransition(update);
```

- Inside one page: since October 2025. `update` changes the DOM and may return a promise. While it waits, the old picture stands still, so load the data first.
- Between two pages of the same origin: `@view-transition { navigation: auto; }` in the CSS of both, inside `@media (prefers-reduced-motion: no-preference)`. Since December 2026.
- Give the one thing that travels a `view-transition-name`. Two visible elements with the same name cancel the transition.

## Lists

Move the row that changed and let the others close the gap. When many rows come in, show them together. One after the other looks good once and is slow every time after that.
