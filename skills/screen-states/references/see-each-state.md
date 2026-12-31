# How to see each state

Change the answer of the network, not the code of the screen. A temporary `if (true) return <Empty />` shows the component, but not whether the screen ever gets there.

## By hand, in Chrome or Edge

| State | Where |
|---|---|
| Slow | Network panel, throttling menu: "3G" or "Slow 4G" |
| Offline | The same menu: "Offline". Load the page first |
| One request fails | Right-click the request and block its address |
| Empty, thousands, long text | Right-click the request, "Override content", and edit the answer |

The browser keeps these settings while the tools are open. Put them back.

## With a script

With Playwright, one route per state:

```ts
import { test, type Route } from "@playwright/test";

const url = "**/api/orders*";
const wait = (ms: number) => new Promise(r => setTimeout(r, ms));

const states: Record<string, (route: Route) => Promise<void>> = {
  empty:   r => r.fulfill({ json: [] }),
  many:    r => r.fulfill({ json: Array.from({ length: 5000 }, (_, i) => order(i)) }),
  long:    r => r.fulfill({ json: [{ ...order(1), customer: "W".repeat(200) }] }),
  failed:  r => r.fulfill({ status: 500, json: { error: "test" } }),
  denied:  r => r.fulfill({ status: 403, json: {} }),
  lost:    r => r.abort(),
  slow:    async r => { await wait(5000); await r.continue(); },
};

for (const [name, answer] of Object.entries(states)) {
  test(`orders: ${name}`, async ({ page }) => {
    await page.route(url, answer);
    await page.goto("/orders");
    await page.waitForTimeout(1000);
    await page.screenshot({ path: `shots/orders-${name}.png` });
  });
}
```

`order` stands for a function that builds one valid row. Open the pictures; the script itself checks nothing. A fixed wait is fine for a picture, not for a real test.

- **Going offline later:** load the page, then `await context.setOffline(true)`, then press the button.
- **An error on the second load:** answer well the first time and with 500 after that. The old content has to stay.
- **Nothing is caught?** The data may be loaded on the server, where the browser's routes do not reach. Point the server at a test address, or prepare the state in the test database. A service worker can hide requests too: set `serviceWorkers: "block"`.

On a phone, use the network settings for developers, or flight mode after the screen has opened.

## Traps

- **`navigator.onLine` is only half true.** `false` means offline. `true` means there is some network, maybe one without internet. Decide by whether your request worked.
- **`Promise.all` turns one failed part into a failed screen.** Use `Promise.allSettled`, or load each part on its own, when the rest is still useful.
- **A timeout is an error with its own message.** `AbortSignal.timeout(10_000)` ends with a `TimeoutError`. "Try again" helps there; for a 403 it does not.
- **A long word pushes the layout apart.** A flex child does not get narrower than its content until it has `min-width: 0`. Then add `overflow-wrap: anywhere`, or cut the text and keep a way to read it all.
- **"0" is a value.** `{count && <Badge />}` prints a lonely 0, and `price || "–"` hides a free item. Compare with `null`.
- **The placeholder has other sizes than the content,** so everything jumps when the data comes.
- **Counting rows that are not all there:** "50 items" when 50 is the size of the page.
- **An error that only a log sees.** If a person has to do something, tell them on the screen.
- **Trying again by itself:** wait longer each time and stop at some point. Ten thousand open pages that ask every second keep a sick server down.
- **Deleting the last row** should lead to the empty state, and deleting the last row of page 7 to page 6.
