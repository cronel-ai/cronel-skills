# The PyTorch loop

Checked with PyTorch 2.16 (December 2026). Print `torch.__version__` first.

## A loop with the usual mistakes marked

```python
scaler = torch.amp.GradScaler("cuda")            # only for float16
for epoch in range(epochs):
    if sampler is not None:
        sampler.set_epoch(epoch)                 # else the same order each epoch
    model.train()                                # again after each validation
    for x, y in train_loader:
        x, y = x.to(device), y.to(device)
        optimizer.zero_grad()
        with torch.autocast("cuda", dtype=torch.float16):
            loss = loss_fn(model(x), y)          # forward and loss only
        scaler.scale(loss).backward()
        scaler.unscale_(optimizer)               # before clipping
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        scaler.step(optimizer)
        scaler.update()
        scheduler.step()                         # after the optimizer
    model.eval()
    with torch.inference_mode():
        validate()
```

With `bfloat16` no scaler is needed. `scheduler.step()` stands per step or per epoch, depending on how its length was computed; check which.

## Silent mistakes

| Mistake | Effect |
|---|---|
| Softmax before `CrossEntropyLoss` | It expects raw values. Training gets slow and stops early, with no error |
| Only `no_grad`, no `eval()` | Dropout stays on, and batch norm keeps learning from the validation data |
| `eval()` never switched back | The rest of the training runs without dropout |
| Shapes `(N, 1)` and `(N,)` in a squared error | They are stretched to `(N, N)`; there is a warning at most. Assert equal shapes |
| Clipping before `unscale_` | It cuts scaled gradients |
| `total += loss` | Keeps the whole graph in memory. Use `loss.item()` or `loss.detach()` |
| Mean of batch means | The small last batch counts too much. Sum up and divide by the number of examples |
| `IterableDataset` with several workers | Each worker returns everything. Split by `get_worker_info()` |
| Gradients collected over k steps | Divide the loss by k |
| Several processes, a score from one | It covers only a part of the data. Collect the sums from all |
| A layer in a plain Python list | Its weights are not found or trained. Use `nn.ModuleList` |

## Saving and going on

Save the weights, the optimizer, the scheduler, the scaler, the epoch and step, and the random states. With the weights alone, training goes on with a jump. Write to a new file and rename it, so that a crash leaves the old one whole.

`torch.load` reads only weights by default (`weights_only=True`). If it refuses a file, do not switch that off for a file from outside: loading it can run code. Prefer `safetensors`.

Try it: stop after 100 steps, go on, and compare the loss with a run that was not stopped.

## The same result again

Set the seeds of `random`, `numpy` and `torch`. PyTorch does not promise equal results between versions, or between CPU and GPU. `torch.use_deterministic_algorithms(True)` gives an error where an operation cannot repeat itself, and makes training slower. For most work, several seeds tell you more than one exact repetition.

## Out of memory, slow

Look before you change anything: `nvidia-smi` and the time for loading a batch compared with the time for a step. If the card waits for data, a faster model does not help. If memory runs out, try smaller batches with collected gradients, `bfloat16`, then checkpointing of activations. Changing the batch size changes the training; adapt the learning rate and say so.

`torch.cuda.amp.autocast` and `torch.cuda.amp.GradScaler` are old names. Use those in `torch.amp`.
