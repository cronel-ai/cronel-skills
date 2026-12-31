Playwright 1.66.1 was the current release on 2026-12-31.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Prefer role, label and text locators; test ids after that | https://playwright.dev/docs/best-practices, https://playwright.dev/docs/locators | 1.66 | 2026-12-31 |
| `expect(await x.isVisible())` looks once; `await expect(x).toBeVisible()` retries | https://playwright.dev/docs/best-practices | 1.66 | 2026-12-31 |
| `networkidle` is discouraged for tests | https://playwright.dev/docs/api/class-page#page-goto | 1.66 | 2026-12-31 |
| Clicks before hydration are lost; disable controls until the page is ready | https://playwright.dev/docs/navigations#hydration | 1.66 | 2026-12-31 |
| Setup project, state file is sensitive, signed-out override, session storage not included, `indexedDB: true` | https://playwright.dev/docs/auth | 1.66 | 2026-12-31 |
| `parallelIndex` is reused after a restart, `workerIndex` is not; one account per worker | https://playwright.dev/docs/test-parallel, https://playwright.dev/docs/auth | 1.66 | 2026-12-31 |
| Test locks since 1.63; held for the whole file in default and serial mode | https://playwright.dev/docs/test-parallel#test-locks | 1.66 | 2026-12-31 |
| `npx playwright trace open/actions/action/snapshot/close` and `retain-on-failure-and-retries` since 1.59 | https://playwright.dev/docs/release-notes#version-159 | 1.59 | 2026-12-31 |
| What each trace mode records and keeps | https://playwright.dev/docs/test-use-options | 1.66 | 2026-12-31 |
| Service workers hide requests from `page.route`; `serviceWorkers: 'block'` | https://playwright.dev/docs/network#missing-network-events-and-service-workers | 1.66 | 2026-12-31 |
| `setFixedTime` keeps timers running; `install` has to come first | https://playwright.dev/docs/clock | 1.66 | 2026-12-31 |
| Changes per version in the table | https://playwright.dev/docs/release-notes | 1.57 to 1.66 | 2026-12-31 |
| Class fields follow `useDefineForClassFields`; a page object that reads `this.page` in a field fails | https://playwright.dev/docs/release-notes#version-165 | 1.65 | 2026-12-31 |
| Component tests with stories; the experimental packages are no longer updated | https://playwright.dev/docs/test-components | 1.62, 1.63 | 2026-12-31 |
