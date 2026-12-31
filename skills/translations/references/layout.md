# Layout, direction and choice of language

## Length

Rough growth from English into other European languages: up to 10 letters 200–300% of the length, a sentence about 130–150%. Short labels grow most, and buttons, tabs and table heads are short labels.

- No fixed width or height on anything that holds text. Let buttons wrap or grow.
- A flex child needs `min-width: 0` before a long word can shrink or break.
- German and Finnish have very long words. `hyphens: auto` works only with the right `lang` attribute.
- Do not solve it with an abbreviation; many languages cannot shorten that word.
- Thai, Vietnamese and Arabic need more line height. A line height of 1 cuts off marks.
- Chinese and Japanese break anywhere; Thai has no spaces between words. Do not split on spaces to shorten a text.
- Check that the font has all letters. Missing ones come from another font and look uneven.

Try it before any translation exists: a test language that makes each text 40% longer and puts brackets around it, `[Šåvé çhåñgéš ~~~~]`. Text without brackets is not translated; a missing bracket is cut off. Many libraries can produce one.

## Right to left

Arabic, Hebrew, Persian and Urdu.

- Set `dir="rtl"` and `lang` on `<html>`, not with CSS.
- Write sides by meaning, not by left and right:

  | Instead of | Write |
  |---|---|
  | `margin-left` | `margin-inline-start` |
  | `left: 0` | `inset-inline-start: 0` |
  | `text-align: left` | `text-align: start` |
  | `border-right` | `border-inline-end` |

- Mirror arrows for "back" and "next", and progress bars. Do not mirror logos, clocks, check marks, media controls, code or phone numbers.
- Text from people may run the other way. Wrap it, or the punctuation and numbers next to it jump: `<bdi>{userName}</bdi>`, or `dir="auto"` on the element that holds only that text. Fields for free text get `dir="auto"` too.
- `transform: translateX()`, `background-position` and gradients do not turn around by themselves.
- Try the arrow keys in menus, tabs and sliders.

## Which language to show

1. What the person chose and saved.
2. What the address says (`/tr/…`), so that a link shows the same to everyone.
3. The languages of the browser (`Accept-Language`), in their order.
4. The default.

Do not decide from the country of the address; people travel, and many countries have several languages. Show each language by its own name: Deutsch, Türkçe, العربية. Language and region are two things: `de-AT` should fall back to `de` before it falls back to English.

For public pages, give each language its own address and link them to each other with `hreflang`.

## Missing texts

Fall back to a language the person can read, never to the bare key. Report the gap in the log or in CI. A half translated legal text is worse than the original; show one language for the whole of it.
