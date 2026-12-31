---
name: forms
description: Builds forms that keep what people typed, check it at the right moment, say how to fix a mistake and send only once. Use it when you add or change a form, sign-up, checkout, settings or search screen, or when people report lost input, double orders, error messages they do not understand or autofill that does not work.
license: MIT
metadata:
  version: "1.1"
---

# Forms

The worst thing a form can do is throw away what somebody typed. The second worst is to send it twice.

1. **Use what the project has:** its form library, its schema, its field and error components.
2. **Ask for less.** For each field, name what happens with the answer. If nothing does, suggest leaving it out.
3. **Describe each field to the browser:** a visible label, `name`, `type`, `autocomplete`, `inputmode`. Take the values from `references/fields.md`.
4. **Check at the right moment.** Say nothing while someone types for the first time, and nothing when they leave an empty field. Check everything on submit. After that, check a wrong field again as it changes, so that the message disappears when the mistake does.
5. **Check on the server too, with the same rules.** The browser check is a comfort; anyone can skip it. Bring server errors back to the field they belong to.
6. **Write messages that say what to do:** "Enter a date after 3 March", not "Invalid date". Put the message at the field and move focus to the first wrong one. Connect the two with `aria-invalid="true"` and `aria-describedby`, only while the message shows; the `accessibility-check` skill has the example.
7. **Keep the input, whatever happens:** a server error, no network, an expired session, the back button. In React 19 a form with `action={fn}` clears its uncontrolled fields when `fn` returns, also when it returns an error. Send the values back:
   ```jsx
   const [state, action, pending] = useActionState(save, { values: {}, errors: {} });
   <input name="email" type="email" defaultValue={state.values.email} />
   ```
   Never send back a password or card number.
8. **Send once.** Mark the button busy and ignore the second press. That does not cover a reload or a retry after a timeout, so make an id when the form opens, send it along, and let the server refuse the second one.
9. **Leave the submit button active** when fields are missing, and show what is missing on press. A grey button does not say why.
10. **Accept what people paste.** Remove spaces and dashes from card, phone and account numbers yourself. Do not reject names with an apostrophe, one letter or no last name.

For more than one screen, drafts, or leaving with unsaved changes: `references/long-forms.md`.

Try it: submit empty; submit wrong; double-click submit; submit with the network off and again with it on; make the server answer with an error; press Enter in a field; let the browser fill it in.

Done when after each of these the typed text is still there, one record exists, and the message says what to do.
