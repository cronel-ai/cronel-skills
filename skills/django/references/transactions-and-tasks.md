# Django transactions, tasks and async

## Transactions

- **Catch a database error outside of `atomic`, not inside.** After an `IntegrityError` the transaction is broken, and the next query fails with `TransactionManagementError`.

  ```python
  try:
      with transaction.atomic():
          Coupon.objects.create(code=code)
  except IntegrityError:
      return "taken"
  ```

- Without `atomic` or `ATOMIC_REQUESTS`, each query commits on its own. Two saves that belong together need a block.
- `select_for_update()` locks only inside a transaction. Outside, it raises an error, but not in `TestCase`, because that wraps each test in a transaction. Test locks with `TransactionTestCase`.

## After the commit

```python
with transaction.atomic():
    order = Order.objects.create(...)
    transaction.on_commit(partial(send_receipt.enqueue, order_id=order.pk))
```

- Give the task the id. A fast worker may otherwise look for a row that is not there yet.
- Bind values with `partial`, not with a `lambda` in a loop; that one sees only the last value.
- If the process dies between commit and callback, the task is lost. If that may not happen, write a row "to be sent" in the same transaction and let a worker collect it.
- In `TestCase` nothing is ever committed, so callbacks do not run. Use `with self.captureOnCommitCallbacks(execute=True):`.

## Tasks

**Built in since 6.0** (`from django.tasks import task`, then `my_task.enqueue(...)`):

- Django has no worker of its own. The default backend runs the task at once, in the request. The user waits, and a crash loses it. The dummy backend never runs anything. For production, install a backend with a queue and start its worker.
- Arguments go through JSON: no model objects, no `datetime`, and a dictionary's number keys come back as text.

**Celery:** `task.delay_on_commit(order.pk)` (since 5.4) does the same as `on_commit`. It returns no task id. Use what the project has; do not add a second system.

A task may run twice in either one. Look at the row's state first and leave if the work is done.

## Async views

- The ORM has methods with `a`: `await Order.objects.aget(pk=pk)`, `async for order in orders`. The normal ones raise `SynchronousOnlyOperation`. Do not switch that check off.
- **Transactions do not work in async code** (still so in 6.1). Put the whole block in one normal function:

  ```python
  order = await sync_to_async(place_order)(user_id, items)   # place_order uses atomic()
  ```

- Set `CONN_MAX_AGE = 0` under ASGI and use the database driver's pool.
- One normal middleware in the chain costs most of the gain. If a view only reads the database, a normal view is simpler.

## Signals

A signal hides who changed what, and bulk calls skip it. For your own code, call a plain function. Keep signals for other people's models.
