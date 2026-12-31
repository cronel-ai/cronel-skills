# Loading: the largest element

Record the page in the browser's Performance panel and click the LCP marker. It names the element and four parts:

| Part | Share of a good result | When it is too long |
|---|---|---|
| Waiting for the first byte | about 40% | Redirects, no cache, slow server, far away |
| Until the file starts to load | under 10% | The browser finds the image late |
| Loading the file | about 40% | Too large, or in line behind others |
| Until it is painted | under 10% | Blocking CSS or scripts, content made by JavaScript |

On sites with a bad LCP, loading the image file is usually the small part. Making the file smaller then only moves the waiting to the next line. Look at parts two and four first.

## The browser finds it late

- The image must be in the first HTML as `<img src>`. Not as a CSS background, not from a carousel script, not in `data-src`, not after a request in the browser.
- No `loading="lazy"` on it. Component libraries and content systems often put it on every image.
- `fetchpriority="high"` on this one image. On more than one or two it loses its effect.
- If it has to stay a CSS background, preload it with the same priority.

```html
<img src="/hero-800.avif" srcset="/hero-800.avif 800w, /hero-1600.avif 1600w"
     sizes="(max-width: 700px) 100vw, 800px" width="800" height="450"
     fetchpriority="high" alt="…">
```

Without `sizes` the browser assumes the full width of the window and takes a file that is too large.

In Next.js 16, `priority` on `next/image` is out of date. Use `loading="eager"` with `fetchPriority="high"`, or `preload`.

## It is painted late

- Text waits for a font: use `font-display: swap` or `optional`.
- The element starts with `opacity: 0` for a fade-in. Invisible elements are left out of the measurement, and the visitor waits as well. Do not animate the largest element.
- A consent, A/B test or tag script in the `<head>` hides the page until it has loaded.
- The page is built in the browser. Send HTML for the first screen from the server.

## Fonts

- WOFF2 only, from your own domain, and only the weights that are used. One variable font may replace four files.
- Preload one or two fonts of the first screen. `crossorigin` is needed even on your own domain; without it the font loads twice:
  ```html
  <link rel="preload" href="/f/text.woff2" as="font" type="font/woff2" crossorigin>
  ```
- Check that a font cut down to fewer letters still holds ğ, ş, ı, ł or ő, if you have readers who need them.

## JavaScript

- Look at a map of the bundle before you remove anything. Common finds: a whole icon set, a date library with all languages, a chart library on a page without charts, two versions of one package, old-browser code that no supported browser needs.
- Load a heavy part when it is needed: an editor on opening it, a map when it comes near the screen. Do not split small components; each piece is another request.
- Third-party scripts are often the largest part. List each one with its size and its owner, and ask which can go. That is the person's decision.
- `async` or `defer` for every script in the `<head>`.

## The next page

On a site where a click loads a whole new page, the browser can fetch it before the click:

```html
<script type="speculationrules">
{ "prefetch": [{ "eagerness": "moderate", "where": { "and": [
  { "href_matches": "/*" }, { "not": { "href_matches": "/logout" } } ] } }] }
</script>
```

Chrome does this, Safari since 27.3; Firefox skips it. Leave out every address that changes something when it is opened: sign-out, language, add to cart. `prerender` (Chrome only) also runs the scripts of the page, so visits are counted that never happened, unless the code waits for `prerenderingchange`. A framework that fetches links itself does not need this.

## Back and forward

A page that the browser keeps in memory comes back at once. It is left out when it listens to `unload`. Use `pagehide` instead, and test it in the Application panel under "Back/forward cache".
