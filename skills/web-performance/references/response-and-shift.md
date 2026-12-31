# Response and layout shift

## INP: slow answers to a click or key

You need the interaction, not the average. In the field, the attribution build of `web-vitals` names the element and the part:

```js
import { onINP } from "web-vitals/attribution";
onINP(({ value, attribution: a }) => report({
  value, target: a.interactionTarget,
  wait: a.inputDelay, work: a.processingDuration, paint: a.presentationDelay,
}));
```

`report` stands for the project's own way of sending events. In the lab, use the Performance panel with a slowed processor, click the same thing, and read the same three parts.

| Long part | Cause | Do |
|---|---|---|
| Waiting before your code | Other scripts are running, often while the page starts | Less JavaScript at the start; break up long tasks |
| Your handler | Too much work before the screen changes | Show the change first, do the rest after |
| Until the next picture | A very large DOM, or reading sizes after changing styles | Draw fewer rows; read first, then write |

Show the change, then let the browser paint:

```js
const pause = () => globalThis.scheduler?.yield ? scheduler.yield()
                                                : new Promise(r => setTimeout(r));
button.addEventListener("click", async () => {
  showBusy();
  await pause();
  recalculate();
});
```

`scheduler.yield` is not in every browser, so keep the second form. In a long loop, pause about every 50 ms, not in every round.

- A `Promise` or `async` alone does not free the browser. The code after `await` on a finished promise runs before the next paint.
- React: mark the slow update with `startTransition` or `useDeferredValue`, and keep the text field itself urgent.
- Long lists: draw only the visible rows, or set `content-visibility: auto` with `contain-intrinsic-size`.
- INP ends at the next paint, so waiting for the network is not in it. A button that shows nothing until the answer comes can have a good INP and still feel broken.
- Heavy calculation belongs in a worker.

## CLS: things that move

The report often names the element that *was moved*. The cause is what appeared above it.

| Cause | Fix |
|---|---|
| Image, video or iframe without a size | `width` and `height` attributes, or `aspect-ratio` |
| Banner, notice or ad that comes later | Keep the space free, or lay it over the page |
| Loading placeholder smaller than the content | Give it the real height |
| Font change | A fallback with matching size (`size-adjust`), or `font-display: optional` |
| Animating `top`, `height`, `margin` | Animate `transform` |
| Content after a click that takes more than 500 ms | Show the space at once; later movement counts against you |

- Movement within 500 ms after a click or key is not counted. Scrolling is not such an action, so content that loads while scrolling does count.
- When the field number is bad and the lab number is good, the shift comes later: scroll to the end slowly, open the menus, wait for the notice.
- To find it, paste this into the console and use the page:
  ```js
  new PerformanceObserver(list => list.getEntries().forEach(e =>
    e.hadRecentInput || console.log(e.value.toFixed(3), e.sources?.map(s => s.node))
  )).observe({ type: "layout-shift", buffered: true });
  ```
  It works in Chrome and Edge, not in Safari or Firefox.
