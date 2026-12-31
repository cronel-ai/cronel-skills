---
name: screen-states
description: Designs and checks every state of a screen, not only the one with perfect data, and shows how to bring each state on the screen to look at it. Use it when you build or change a page, list, card or dashboard that loads data, or when someone reports a blank page, an endless spinner or text that breaks the layout.
license: MIT
metadata:
  version: "1.1"
---

# Screen states

You build a screen with three tidy rows. People meet it with none, with ten thousand, on a train, or without permission.

1. **List what can happen** for each piece of data on the screen. Say in one line what the screen does; "cannot happen, because …" is an answer too.

   | State | The screen |
   |---|---|
   | First load | Keeps the final shape. A placeholder only after about 300 ms, so that a fast answer does not flash |
   | Loading again | Keeps the old content, with a small sign. Does not go blank |
   | Empty, never used | Says what will be here, and offers the first step |
   | Empty, because of a filter | Names the filter and offers to clear it |
   | Failed | Says what failed, keeps what was there, offers to try again |
   | Partly failed | Shows the parts that came; the broken part says so in its own place |
   | Offline or slow | Says so, keeps the input, goes on when the network is back |
   | Not allowed | Says that, and whom to ask. Not an empty list, not a button that then fails |
   | Gone | Deleted, or changed by someone else meanwhile |
   | One, and thousands | "1 item"; a limit, a search, paging |
   | Very short and very long text | One letter, 200 letters without a space, no picture, zero, a minus sign |

2. **Never show an error as empty.** `catch { return [] }` tells a customer that the orders are gone. Search your change for it. `fetch` does not fail on 404 or 500 either, so check `res.ok`.
3. **Tell the states apart in the code.** One value with a name (`loading`, `ready`, `failed`) cannot say two things at once. Separate `isLoading` and `error` can.
4. **Put a limit on waiting.** A request without a timeout is an endless spinner. After about ten seconds say what is happening.
5. **Look at each state.** Make it happen, take a picture, look at it, also in a narrow window. How: `references/see-each-state.md`.
6. **Nothing jumps from one state to the next.** Keep room for an error text, or it pushes the button away. "Saving…" keeps the button's width. Changing numbers get `font-variant-numeric: tabular-nums`.
7. **Say the change to people who cannot see it.** "12 results" goes into an element with `role="status"`, an error into `role="alert"`. The element exists before its text; the focus stays.
8. **Use the project's own** empty, error and loading components. If there are none, make one each.

For a new column, look only at long, missing and zero values.

Done when each state on your list has been seen, not only written, and you say which ones you could not produce.
