# Fields

| Asks for | `type` | `autocomplete` | `inputmode` and notes |
|---|---|---|---|
| Email for sign-in | `email` | `username` | Password managers look for `username` |
| Email for contact | `email` | `email` | |
| Password at sign-in | `password` | `current-password` | Allow paste; offer "show" |
| New password | `password` | `new-password` | On both fields if you ask twice. Show the rules before the mistake |
| Code from a message or an app | `text` | `one-time-code` | `numeric`; one field, not six |
| Phone | `tel` | `tel` | |
| Full name | `text` | `name` | One field, unless the parts are really needed |
| Street, postcode, country | `text` | `street-address`, `postal-code`, `country` | Postcodes can hold letters; put `shipping` or `billing` in front |
| Card number | `text` | `cc-number` | `numeric` |
| Amount | `text` | `transaction-amount` | `decimal`; accept comma and point |
| How many | `number` | `off` | The only good use of `number` |
| Known date, such as a birthday | three `text` fields | `bday-day`, `bday-month`, `bday-year` | `numeric`; a calendar is slow for a date 40 years ago |
| Date near today | `date` | `off` | |

## Traps

- **`type="number"` is for quantities.** In some browsers scrolling over a focused field changes the number, and the value is an empty string when the text is not a number. Then your code sees "empty" while the person sees "12,5". `validity.badInput` tells the two apart. The default `step` of 1 makes 1.5 invalid.
- **`type="date"` always has the value `yyyy-mm-dd`,** however it is shown. `new Date("2026-03-01")` is midnight in UTC, which is the day before in America. Keep it as text or as a plain date.
- **A `<button>` in a form submits it** unless it has `type="button"`. "Show password", "Add row" and the close cross need that.
- **`disabled` fields are not sent** and cannot get focus. Use `readonly` for a value that belongs to the form. If you disable all fields while sending, read their values first.
- **A field without `name` is not sent** by a native form or `FormData`. An unchecked checkbox is not sent either.
- **`autocomplete="off"` does not stop password managers.** Do not fight them, and keep `name` and `id` the same on every render.
- **Enter in your own key handler:** test `event.isComposing` first. In Japanese, Chinese and Korean, Enter confirms the word that is being written.
- **A placeholder is not a label.** It disappears with the first letter. Use it for an example at most.
- **Native messages and your own together** show two bubbles. Put `noValidate` on the form when you show your own; the `required` and `type` attributes stay useful.
- **`maxlength` cuts a pasted text without a word.** Let the text in, show how much is too much, and check on submit.
- Set `enterkeyhint` (`next`, `search`, `send`) for the label of the key on a phone.
- A `textarea` can grow with its text through `field-sizing: content`. All current browsers have it since June 2026; older ones keep the fixed size.

## Names, addresses, emails

- Check an email with a loose rule: one `@` and something on both sides. Only a message that arrives proves the address. Trim spaces, and keep the capitals as typed for display.
- Compare without capitals in one place, on the server. The Turkish i makes this a trap; see the `translations` skill.
- Do not guess the country from the language.
