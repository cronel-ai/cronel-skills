# Sign in once, reuse it

A setup project signs in through the real page and saves the browser state. The other tests start from it.

```ts
// tests/auth.setup.ts
import { test as setup, expect } from '@playwright/test';

setup('sign in', async ({ page }) => {
  await page.goto('/login');
  await page.getByLabel('Email').fill(process.env.E2E_USER!);
  await page.getByLabel('Password').fill(process.env.E2E_PASSWORD!);
  await page.getByRole('button', { name: 'Sign in' }).click();
  // Wait for proof that you are in. Saving earlier stores a state without cookies.
  await expect(page.getByRole('button', { name: 'Account' })).toBeVisible();
  await page.context().storageState({ path: 'playwright/.auth/user.json' });
});
```

```ts
// playwright.config.ts
projects: [
  { name: 'setup', testMatch: /.*\.setup\.ts/ },
  {
    name: 'chromium',
    use: { ...devices['Desktop Chrome'], storageState: 'playwright/.auth/user.json' },
    dependencies: ['setup'],
  },
],
```

What goes wrong:

- **The state file is a key.** Whoever has it is signed in. Put `playwright/.auth` in `.gitignore`, and do not upload it as a build result.
- **Not everything is saved.** Cookies and local storage are. IndexedDB is saved only with `storageState({ path, indexedDB: true })`; some sign-in libraries keep their token there. Session storage is not saved at all; write it back with `addInitScript`.
- **It runs out.** When all tests suddenly land on the sign-in page, the saved session is old. Delete the file and run the setup again.
- **Tests of the sign-in page itself** need to start signed out: `test.use({ storageState: { cookies: [], origins: [] } })`.

## Tests that change things on the server

One shared account is fine while tests only read. When they write, two tests at the same time see each other's changes. In this order:

1. Each test makes its own record with a unique name and looks only at that one.
2. Each parallel worker has its own account. Sign in inside a fixture with `{ scope: 'worker' }` and pick the account with `test.info().parallelIndex`. This number is reused after a restart, so you need as many accounts as workers. `workerIndex` keeps growing.
3. For a setting that exists only once, such as a site-wide switch, give the tests a common lock (1.63 or later):
   ```ts
   test('turns maintenance mode on', { lock: 'maintenance' }, async ({ page }) => { /* … */ });
   ```
   Without `fullyParallel`, the lock is held for the whole file.

## Several roles

Save one file per role. In one test, open a second context for the second person instead of signing out and in:

```ts
const admin = await browser.newContext({ storageState: 'playwright/.auth/admin.json' });
```
