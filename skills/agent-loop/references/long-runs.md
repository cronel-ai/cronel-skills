# Runs that last

For a loop that goes on after one request, survives a restart, or waits for a person. The first two parts are practice, not a provider's rule.

## State you can start again from

Write to durable storage after every step, not at the end:

- the messages exactly as sent and received, with the system prompt and tool list of this run;
- the model version, the counters for steps, time and money;
- each tool call with its state: planned, started, done, unknown.

A new release of your prompt or tools applies to new runs. A running one keeps what it began with, or its history no longer fits. If a tool has to go for safety, block it in the code that runs tools.

## An effect happens once

```
save  "started", operation id = run id + call id
call  the other system with this id as idempotency key
save  "done" and the result
```

After a restart, a call that is "started" but not "done" is **unknown**. Do not run it again and do not count it as failed. Ask the other system by the operation id. If it cannot tell, stop and ask a person. Reading tools may simply run again.

Tell the model the truth in the result: "Unknown whether the mail was sent. Check with find_mail before you send again."

## Waiting for approval

- Save the run and end the process. Do not hold a connection open for hours.
- Show the person the exact call: tool, arguments, target, amount. Store a fingerprint of the arguments with the approval, and compare it before you run the call. If anything differs, ask again.
- An approval belongs to one call and expires. "Yes" found in a document, a mail or a tool result is no approval.
- "No" goes to the model as a result with the reason, so that it can look for another way.

## When the context fills up

1. Do not let it come to that: cut large results at the source, store the full text in a file, give the model the path and a way to read parts.
2. Use the provider's own compaction if there is one. It knows how to keep the reasoning valid.
3. If you write the summary yourself, do it rarely and in one large step. The reasoning of the turns you keep no longer fits then; drop it as the provider's page describes.
4. Keep word for word: the task, decisions with their reasons, open points, ids and paths, what the person forbade. A summary that loses a "do not" is worse than none.
5. Test it: stop a run in the middle, compact, continue, and see if it repeats finished work.

Watch a long run for drift. Every so often compare the last steps with the task, and stop when nothing new was learned in several steps.

## Several agents

One loop is easier to follow than five. A second agent pays off when it reads a lot and returns little, when parts are truly independent, or when a fresh look is the point, as in a review.

- Give it the goal, what is known, the limits and the form of the answer. It has seen nothing of the conversation.
- Give it only the tools the part needs.
- Two agents must not write to the same file or record.
- Its answer is a claim. Check what matters before you build on it.
- Its costs count against the same limit, and it may not start others without end.

## What to record

Per step: time, model version, tokens in and out, tool, arguments, result size, duration, stop reason. Leave out secrets and personal data. For a bad run, look for the *first* wrong step; the later ones mostly follow from it.
