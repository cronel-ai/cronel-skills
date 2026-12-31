---
name: web-performance
description: Makes a web page load, react and hold still faster by reading real-user numbers first, finding the slow part of the metric and proving the gain. Use it when a page feels slow, a Core Web Vitals or Lighthouse result is bad, the layout jumps, clicks lag, or you add a hero image, a font or a third-party script.
license: MIT
metadata:
  version: "1.1"
---

# Web performance

Agents compress the images and wrap components in `memo`. The time is usually lost somewhere else, so measure which part is slow before you change anything.

1. **Read what real visitors get,** phones and computers apart. Take the project's own monitoring, or PageSpeed Insights for a public page with enough visitors. Good means that 75% of visits reach:

   | Metric | Good | Says |
   |---|---|---|
   | LCP | 2.5 s or less | The largest element is on the screen |
   | INP | 200 ms or less | The page answers a click, tap or key |
   | CLS | 0.1 or less | Things stay where they are |

   Without such numbers, say that you only have lab results.
2. **Repeat it in the lab.** Use a production build, never the dev server. Set the browser tools to slow 4G and a slower processor, with an empty cache. Run it five times and write down the middle value. One run proves nothing.
3. **Find the part that takes the time,** then open the file for it:
   - LCP: `references/loading.md`
   - INP and CLS: `references/response-and-shift.md`
4. **Change one thing and measure again** in the same way. If the number did not move, take the change out.
5. **Keep it from coming back:** a size limit for JavaScript in CI, or an alert on the real-user numbers. Suggest it; do not add a service without asking.

Traps:

- **Lab and field answer different questions.** Lighthouse presses nothing, so it cannot measure INP; its blocking time is only a hint. It also misses shifts that come while scrolling. A score of 100 can go with bad field numbers.
- **Field data in PageSpeed Insights covers 28 days.** Your fix shows up slowly. Do not call it failed after two days.
- **Clicks inside a single-page app** are not page loads. Chrome can measure them separately since version 151; the `web-vitals` library (version 6) reports them only with `reportSoftNavs: true`. Say which one a number is about.
- **Safari reports LCP and INP only since December 2025, and still no CLS.** Older numbers come mostly from Chrome.
- **Preloading many things** makes the important one slower.

If the server itself needs a second to answer, start there: the `performance-investigation` skill.

Done when you can show the same measurement before and after, on the same settings, and name what the visitor notices.
