---
name: contract-tests
description: Keeps two services, or an app and its API, in agreement, so that one can be released without breaking the other. Use it when one program reads what another sends, when you change a response, an event or a shared schema, or when both sides pass their tests and still fail together.
license: MIT
metadata:
  version: "1.0"
---

# Contract tests

Each side tests against its own idea of the other. The mock on one side and the real answer on the other drift apart, and every test stays green. A contract test compares the two ideas.

1. **Find who reads it.** Search for the callers, and for each one the fields it really uses. Include old app versions still on phones, scheduled jobs, reports, and messages already waiting in a queue. If you cannot find out, say so: then every change counts as breaking.
2. **Choose the lightest check that covers it:**
   - a schema in the repository (OpenAPI, Protobuf, an event schema) and a tool that compares it with the last released one;
   - expectations written by each reader and run against the sender, for example with Pact, when separate teams release at separate times;
   - a shared types package only shows that both sides compile. It says nothing about the versions that run.
3. **The reader states only what it uses.** Match the kind of value, not the value. Leave out fields it ignores and rules that belong to the sender. A strict expectation blocks harmless changes, and people learn to switch it off.
4. **Check it against the real sender:** its routes, its serialiser, a known state of its data. An expectation that nobody runs against the real thing is only a mock.
5. **Test sending as well.** Most servers ignore an unknown field and answer 200. Expect the value you sent to come back in the answer; that catches the misspelled name.
6. **Compare with what is live, not with the main branch.** The question is whether this version works with the versions running now. With Pact: `can-i-deploy --to-environment production` before the release, and `record-deployment` after it. Without the second, the first knows nothing.

**Is it a breaking change?** It depends on the direction: a new required field is harmless in an answer and breaks a request. The table for both directions, Protobuf, JSON and events is in `references/breaking-changes.md`.

When it breaks: add the new form beside the old one, move the readers, measure that the old one is no longer used, then remove it in a later release. Do not change the expectation to match the new answer unless its owner agrees.

Done when renaming one field that is really used makes the check fail on the side that made the change, before it is released.
