# What the tools do by themselves

Look at the installed version and at the settings in the tool's own admin pages. Some of what follows is switched on there and does not appear in the code.

## Page views in a single-page app

| Tool | By itself | So |
|---|---|---|
| Google Analytics 4 | Sends `page_view` on load, and on changes of the browser history when enhanced measurement is on | Turn that off before you send your own; `send_page_view: false` stops the one on load |
| PostHog | Depends on `defaults` in the setup. A date from 2025-05-24 on also counts moves inside the app | A change of only `?page=2` or `#part` is not counted unless you ask for it |
| Mixpanel | Only with `track_pageview` or autocapture | Look for both before you add a third |
| Amplitude | Part of autocapture, on by default | Set each part of `autocapture` openly |

Sign of a double count: every page has exactly two views, or the number doubles on the day of a release.

## The same event twice

| Tool | What it treats as the same |
|---|---|
| Google Analytics 4 | `purchase` with the same `transaction_id` from the same person. An **empty** id is an id as well: all those purchases become one |
| Mixpanel | Same event name, person, time and `$insert_id`. Without an `$insert_id` nothing is removed. Raw exports still contain the repeats |
| Amplitude | Same `insert_id` on the same device within seven days |

Build the id from the thing, not from the attempt:

```ts
track("invoice_paid", { $insert_id: crypto.randomUUID() });   // wrong: a new id for each retry
track("invoice_paid", { $insert_id: `paid-${invoice.id}` });  // right
```

With Mixpanel the time has to be the same too: send the time of the payment, not of the attempt.

For any other tool, look it up. If it removes nothing, remember on your side that the event was sent.

## Sign-in and sign-out

| Tool | After sign-in | At sign-out |
|---|---|---|
| Google Analytics 4 | `user_id` | `user_id: null`. For someone who never signed in, send nothing |
| PostHog | `identify(id)` | `reset()` |
| Mixpanel | `identify(id)` | `reset()` |
| Amplitude | `setUserId(id)` | `reset()` |

A session that runs out is a sign-out too. On the server there is no current person: pass the id with each event. Do not use one shared id such as `"system"` for things that belong to nobody.

## Leaving the page

Events wait in a queue and are lost when the page closes. `unload` often does not fire on phones. If the tool does not handle it:

```js
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden") navigator.sendBeacon("/events", body);
});
```

At most 64 KiB. For a click that leads to another site, PostHog needs both `transport: "sendBeacon"` and `send_instantly: true`.

## Limits that cut without a word

Google Analytics 4: event names up to 40 characters, 25 parameters for each event, 100 characters for a value. What is over the limit is not recorded. A new parameter shows up in reports only after someone has registered it as a custom dimension.

## Personal data

Google forbids data that identifies a person, also in page addresses and titles. The page address is sent by itself, so `/reset?email=…` is already a breach. Clean the address before the first event, or take the value out of the address. Look also at session recordings and automatic click texts: they can contain names from the screen.

## Seeing it

- Google Analytics: DebugView, with `debug_mode: true` for your own device.
- PostHog: `posthog.debug()` in the console, or `?__posthog_debug=true` in the address.
- Mixpanel: `debug: true` in the setup.
- Amplitude: User Lookup, by user or device id.
- All: the network panel. Read what is really in the body.

Keep test traffic out of the real numbers: a separate project or key for development.
