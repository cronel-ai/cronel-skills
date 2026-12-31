---
name: test-data
description: Sets up small, readable test data in which every test names only what matters to it, with no real people, no shared rows and a fixed clock. Use it when tests need records, fixtures, factories or a seeded database, or when changing one fixture breaks tests elsewhere.
license: MIT
metadata:
  version: "1.0"
---

# Test data

From the test alone, a reader should see why the result is right. Everything that does not matter for it stays out of sight.

1. **Use what the project has.** Look for factories, builders, fixtures and seeds, and extend them. A second way to make a customer is worse than an imperfect first one.
2. **A builder fills in, the test names what counts:**
   ```ts
   let n = 0;
   export const anOrder = (over: Partial<Order> = {}): Order => ({
     id: `order-${++n}`,
     status: 'open',
     totalCents: 1000,
     lines: [],                                  // new on every call, never a shared constant
     placedAt: new Date('2027-01-15T10:00:00Z'),
     ...over,
   });

   const paid = anOrder({ status: 'paid', totalCents: 4200 });
   ```
   If the check depends on a value, write it in the test, even when it equals the default. Otherwise a change of the default breaks tests that never mention it, or makes them pass for no reason.
3. **Only build what can exist.** Rows written straight into tables can break rules the product keeps. Create them through the product's own code, or run its validation on the builder's result in one test.
4. **Every test owns its rows.** Give them unique values and look only for those. "The table has 3 rows" fails as soon as another test runs beside it. If the tests use a database, read `references/database-tests.md`.
5. **Hold time and chance still.**
   - Pass the clock in, or fake only the date. A database driver that waits on a faked timer hangs: `vi.useFakeTimers({ toFake: ['Date'], now: new Date('2027-01-15T10:00:00Z') })`.
   - Print the seed of random data, so that a failure can be repeated. A seed is not enough for "last week" helpers such as `faker.date.recent()`; they also need a fixed reference date.
   - Do not check generated names. The same seed gives other names after an upgrade.
6. **No real people.** Not a copy of production, and not one with the names removed: addresses, free text and rare combinations still point to someone. Use values that can never reach anybody: `example.com`, names under `.test`, the addresses `192.0.2.0/24`, the US numbers 555-0100 to 555-0199, the payment provider's published test cards.
7. **Cut recorded answers down** to the fields the code reads. Take out tokens, cookies and names. Note where and when it was recorded.

**Stop and ask** before you read, copy or export production data, for any reason.

Done when each test passes alone, in any order and twice in a row, and you can understand its data without opening another file.
