# Long forms, drafts and server errors

## One page or steps

Use one page while it can be read in one look. Use steps when a later question depends on an earlier answer, or when people stop in the middle. Then:

- Give each step its own address, so that the back button goes one step back and not out of the form.
- Check a step when leaving it, and everything again at the end on the server.
- Show the answers before the last press, with a way to change each one that returns to the summary.
- Keep the answers of a branch that is hidden now, but do not send them.

## Many errors

With more than a few fields, add a summary above the form: how many things are wrong, each one a link to its field. Move focus to the summary, and put "Error: " in front of the page title. With one or two fields, focus on the first wrong field is enough.

An error in a closed section, another tab or an earlier step has to be visible from where the person is. Open the section, or mark the tab.

## Errors from the server

Give the browser one shape and use it for every form:

```json
{ "errors": { "email": "This address already has an account. Sign in instead." }, "form": null }
```

| What happened | What the form does |
|---|---|
| A field is refused (400, 422) | Message at the field, focus there |
| Someone else changed the record (409) | Keep the input, show what is different, let the person choose |
| Session ended (401) | Keep the input, sign in in a dialog or a new tab, then send again |
| Too many tries (429) | Say when to try again; do not retry on your own |
| Server error or no network | Message near the button: "Not saved. Your text is still here." and a button to try again |
| No answer in time | You do not know whether it worked. Send again with the same id, so the server can answer with the first result |

An error for a field that is not on the screen belongs in the general message. Without that, the button seems to do nothing. Log it as well.

## Drafts

- Save a draft when losing it would cost more than a minute of work. Wait about a second after the last key.
- Use a key with the form, the record and the user in it. On a shared computer a draft must not show up for the next person. Delete it after sending and at sign-out.
- Never store passwords, card numbers, codes or health data in the browser.
- When the saved draft is older than the record on the server, ask which one to keep.
- Say it on the screen: "Draft saved 14:02".

## Leaving with unsaved changes

- Compare with the first values, not "was a key pressed".
- `beforeunload` covers closing and reloading only. Add it when there is a change, remove it after saving. You cannot choose its text, and phones often do not send it at all, so a draft is the real protection.
- Going to another page inside a single-page app needs the router's own blocker.

## Saving without a button

- Show the state at the field: saving, saved, failed.
- Send only the newest value, and ignore answers to older ones.
- Do not mix: one part of the screen that saves by itself beside a "Save" button leaves people unsure.
- Use a button for money, rights, publishing and anything that other people see at once.

## File fields

Browsers do not let you refill a file field after an error. Upload the file first, keep its id in the form, and show the name. See the `file-uploads` skill.
