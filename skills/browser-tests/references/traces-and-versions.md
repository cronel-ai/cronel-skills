# Traces, and what changed

## Read a trace without a window

From 1.59 the trace can be read as text:

```sh
npx playwright trace open test-results/<test>/trace.zip
npx playwright trace actions --grep="expect"      # numbered list; failed steps are marked
npx playwright trace action 9                     # what was expected, what was there
npx playwright trace snapshot 9 --name after      # the page after that step
npx playwright trace close
```

On older versions, `npx playwright show-trace <file>` opens a window. A trace holds page content, headers and typed text. Treat one from a real account as private.

Read in this order: the failing step, the page just before it, then the requests in between. Decide whether the page was wrong, slow, or simply different from what the test assumed. Only then change something.

| `trace` value | Use |
|---|---|
| `retain-on-failure` | The normal choice. You get the first failure |
| `on-first-retry` | Smaller, but the first failure is not recorded and there is nothing without retries |
| `retain-on-failure-and-retries` (1.59) | For a test that passes on the second try: compare both runs |

## Requests that `page.route` does not see

A service worker answers before the route does. Set `serviceWorkers: 'block'` in `use` when a mock seems to be ignored.

## Time

`await page.clock.setFixedTime(new Date('2027-03-01T09:00:00Z'))` before `goto` holds the date and leaves timers running. Use `clock.install()` only when you need to move the timers as well, and call it before anything else touches time. Set `timezoneId` and `locale` in the config, or the result depends on the machine.

## Pictures

Use `toHaveScreenshot` only for things that are about looks. Pictures from macOS and Linux differ, so make and compare them on the same system, normally the CI image. Cover changing areas with `mask`. Look at a new picture before you accept it with `--update-snapshots`.

For structure, `toMatchAriaSnapshot` breaks less often.

## Changes that surprise

Check the installed version before you use or repair one of these.

| Version | Change |
|---|---|
| 1.57 | `page.accessibility` is gone |
| 1.58 | The `_react` and `_vue` selectors are gone |
| 1.62 | Component tests with stories and a built-in `mount`, in place of the `experimental-ct` packages |
| 1.63 | Named test locks; the old component-testing packages get no more updates |
| 1.64 | `--shuffle` runs tests in random order; `locator.within()`. A device from `devices` also sets the size of the `screen`. What is inside a hidden iframe counts as hidden |
| 1.65 | Actions wait until an element is no longer `inert`; Node.js 20 is no longer tested. Class fields follow the tsconfig, see below |
| 1.66 | `locateOnlyVisible` option; ARIA snapshots now show `[required]`; the default path of cookies added by `url` changed |

From 1.65 this page object fails with "Cannot read properties of undefined" when the tsconfig has a `target` of ES2022 or later, or none. The field is filled before `page` is:

```ts
readonly save = this.page.getByRole('button', { name: 'Save' });   // wrong
constructor(private readonly page: Page) {}

readonly save: Locator;                                            // right
constructor(page: Page) { this.save = page.getByRole('button', { name: 'Save' }); }
```

After an upgrade, read the breaking changes of every version in between, not only the newest.
