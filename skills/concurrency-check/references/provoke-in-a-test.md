# Provoke a race in a test

A test that starts two calls and passes proves little: they may have run one after the other. Hold both inside the gap, then let them go. Check the end state (one charge, stock not below zero), not the order of steps.

## JavaScript: a meeting point

Put it into a fake that the code already receives, so production code needs no hook.

```js
import test from "node:test";
import assert from "node:assert/strict";
import { setTimeout as sleep } from "node:timers/promises";

function meetingPoint(count, limit = 200) {
  let inside = 0, open;
  const everyone = new Promise((resolve) => (open = resolve));
  return () => {
    if (++inside === count) open();
    return Promise.race([everyone, sleep(limit)]);
  };
}

test("two clicks, one charge", async () => {
  const meet = meetingPoint(2);
  const charges = [];
  const payments = { async charge(id) { await meet(); charges.push(id); } };
  const shop = createShop({ payments });
  await Promise.allSettled([shop.pay("order-1"), shop.pay("order-1")]);
  assert.equal(charges.length, 1);
});
```

The time limit matters. Once the code is right, only one caller gets in, and without the limit it waits for ever. In Python with threads, `threading.Barrier(2, timeout=0.2)` does the same.

## SQL: two connections

One connection cannot show the race, and neither can a test that wraps everything in one transaction. Open two and step through them:

```
A: begin; select stock from items where id = 1;         -- 1
B: begin; select stock from items where id = 1;         -- 1
A: update items set stock = 0 where id = 1; commit;
B: update items set stock = 0 where id = 1; commit;     -- two sales, one item
```

With `update items set stock = stock - 1 where id = 1 and stock > 0`, B waits for A, looks at the new row and changes 0 rows (PostgreSQL, read committed). Send B's statement without waiting for its answer, or the test blocks itself.

Under `repeatable read` and `serializable`, B gets error 40001 instead. Then the program has to run the whole transaction again, reads included.

A fake database in memory does not have these rules. Use the real one.

## Go: the detector and the fake clock

- `go test -race` reports only races in code that ran during the test. It says nothing about paths without a test, and nothing about races in the database.
- `testing/synctest` (since 1.25) runs a test with a fake clock, so time-outs and expiry need no real waiting:

```go
func TestLockExpires(t *testing.T) {
	synctest.Test(t, func(t *testing.T) {
		l := NewLock(time.Minute)
		l.Take("a")
		time.Sleep(time.Minute + time.Second) // returns at once
		if !l.Take("b") {
			t.Fatal("the lock did not expire")
		}
	})
}
```

## When it cannot be held

If the gap is inside a library, start 50 callers at once and repeat the run many times. Write down how often it fails without the fix. "Fails 7 of 20 runs without, 0 of 200 with" is evidence. "Passed" is not.
