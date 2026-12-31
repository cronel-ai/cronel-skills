---
name: quick-prototype
description: Builds a small throwaway version to answer one question, then reports the answer and throws the code away. Use it when nobody knows yet whether an idea works, how it should feel, or which of two approaches is better.
license: MIT
metadata:
  version: "1.1"
---

# Quick prototype

A prototype produces an answer, not a feature. The danger is not that it is ugly. The danger is that it is kept.

1. **Write the question** and what each answer would lead to. "Can the browser draw 10,000 cards while it scrolls smoothly? If not, we load pages." Without a question, build the real thing.
2. **Choose what to fake.** Everything that does not affect the answer: sign-in, saving, error handling, looks. Do not fake the part the question is about. A speed question needs data of the real size; a question about feel needs a screen that can be touched.
3. **Work apart from the product:** a scratch folder or a branch whose name says `prototype`. No real customers' data, no production keys, no change to shared settings.
4. **Set a limit,** such as an hour or a number of attempts. If it is reached without an answer, that is a result as well: report what stood in the way.
5. **For a choice between two, build both,** equally rough, with the same data. One finished and one half-finished version always favours the finished one.
   **For a question about look or feel,** build about three that differ in structure: what comes first, how dense it is, how one works with it. Three colours of the same layout answer nothing. Put them behind one switch, each at full size and in its real place. The person chooses.
6. **Report:**
   - the question and the answer, with the measurement or a picture;
   - what was faked, and so is still unknown;
   - what you would build now.
7. **Throw it away.** Do not merge it. Write the real version new, with tests, and take from the prototype only what you learned. If the person wants to keep the code, say what is missing: tests, errors, permissions, security.

Done when the question has an answer that you can show, and no part of the product depends on the prototype.
