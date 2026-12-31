# On a web page

Use the project's own components first. If one of them gets something here wrong, repair it there and not on one screen.

## An error message

```html
<!-- wrong: red and near the field, but not connected with it -->
<input id="mail" class="error"><p class="red">Enter an address with an @</p>
<!-- right -->
<label for="mail">Email</label>
<input id="mail" aria-invalid="true" aria-describedby="mail-error">
<p id="mail-error">Enter an address with an @</p>
```

- Set both attributes only while the message shows. A hidden text that is still referred to gets read out all the same.
- If the field has a hint too, name both: `aria-describedby="mail-hint mail-error"`.
- Do not mark an empty required field as wrong before the person has tried to send the form.
- After a failed try, move the focus to the first wrong field, or to a summary with links if the project has one.

## A dialog

Use `<dialog>` and open it with `showModal()`. Then the page behind cannot be used, Escape closes it, and the focus goes back afterwards. With the `open` attribute or `show()` you get none of the first two.

- Give it a name: `aria-labelledby` with the id of its heading.
- Put `autofocus` on what the person needs first. Where something gets deleted, that is the harmless button.
- If the button that opened it is gone afterwards, choose a sensible place for the focus yourself.
- If you cannot use `<dialog>`, put `inert` on everything behind.

## A message that appears by itself

"Saved", "3 results", "Connection lost": a screen reader has to say it, and the focus stays where it is.

```jsx
{saved && <p role="status">Saved</p>}      // wrong: the region arrives together with its text and is often not read
<p role="status">{saved ? "Saved" : ""}</p> // right: the region was there before
```

`role="status"` waits for a pause, `role="alert"` interrupts. Keep the second for what cannot wait. Only the text is read, so a button inside needs another way to be reached.

## A control of your own

- `<button>` does something, `<a href>` goes somewhere. A `<div>` with a click handler has no role, no focus and no Enter key.
- A tab list, menu or combo box comes with a fixed set of keys. Take the pattern from the ARIA Authoring Practices Guide, or a tested component. Half of a pattern is worse than plain buttons: the role promises keys that do nothing.
- Never put `aria-hidden="true"` on or around something that can take the focus. The person lands on a control without a name. Use `inert`.
- The visible text of a button belongs in its name, or people who steer by voice cannot call it.

## What gets overlooked

| Look at | Needed |
|---|---|
| Sticky headers, footers and cookie bars | They do not fully cover the control that has the focus |
| Small icons | 24 by 24 pixels, or that much room around them |
| Drag and drop, sliders | Also possible with single presses |
| 320 pixels wide, the same as 400% zoom at 1280 | No scrolling in two directions, except for maps, wide tables and the like |
| `outline: none` with a ring made of `box-shadow` | High-contrast mode removes shadows. Keep `outline: 2px solid transparent` beside it |
| `prefers-reduced-motion` | Movement made by JavaScript asks for it as well |

## Checking it

1. Run the project's checker, for example axe, on the page and again with the dialog open and the errors showing. Its makers say it finds a little more than half of the problems on average.
2. Go through the task with Tab, Shift+Tab, Enter, Space, Escape and the arrow keys. Watch where the focus is after every step.
3. Read the browser's accessibility tree for each new control: name, role, state.
4. What it sounds like in a screen reader, a person has to hear. Write down the page, the keys and the sentence they should hear.
