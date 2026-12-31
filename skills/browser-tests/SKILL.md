---
name: browser-tests
description: Writes end-to-end tests with Playwright that survive a redesign, wait for what a person sees and leave a trace when they fail. Use it when a user journey needs a test in a real browser, or when existing browser tests break with every change of the page.
license: MIT
metadata:
  version: "1.0"
---

# Browser tests

A browser test should follow what a person does and sees. Most bad ones hang on the markup or on a guess about time.

1. **Look first.** Read the config, the fixtures, how existing tests sign in, and the installed version (`npx playwright --version`). A rule you can test in a plain function does not need a browser.
2. **Find things by role and name:** `getByRole('button', { name: 'Save' })`, then label, then text, then test id. No role or name to use? Then a screen reader has the same problem. Repair the page or report it; do not write a CSS path.
   When a locator matches several elements, narrow it down with the region or row around it. `.first()` hides the second match.
3. **Wait for what shows, not for time:**
   ```ts
   // wrong: a guess, then a single look
   await page.waitForTimeout(2000);
   expect(await page.getByText('Saved').isVisible()).toBe(true);
   // right: looks again until it is there
   await expect(page.getByText('Saved')).toBeVisible();
   ```
   `networkidle` is a guess too.
4. **Take care with "is not there".** `toBeHidden()` and `toHaveCount(0)` pass at once on a page that has not loaded. First wait for something that proves the list or the answer has arrived.
5. **A click that does nothing** often lands before the page's scripts are ready. Keep the control disabled until it works, in the product. A pause in the test only hides what quick visitors meet too.
6. **Let every test run alone.** It makes its own data. Tests that change the same account need separate accounts. To sign in once and reuse it, follow `references/sign-in.md`.
7. **Fake only what is not yours.** Answer third parties with `page.route`, set before `goto`. Keep your own server real in at least one test per journey.
8. **Record failures** with `trace: 'retain-on-failure'`, and read the trace before you touch the test. Open `references/traces-and-versions.md` for how to do that without a window, and before you use an option you remember.
9. **Try the test itself:** `npx playwright test <file> --repeat-each=10`, then the whole suite in parallel. Break the feature once and see it fail for that reason.

Do not raise a time limit or add a retry to get to green. Use the `flaky-tests` skill.

Done when the test passes ten times in a row and within the suite, fails when the feature is broken, and has no fixed waits.
