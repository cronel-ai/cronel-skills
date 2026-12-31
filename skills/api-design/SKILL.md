---
name: api-design
description: "Designs or changes an interface other code calls: an HTTP endpoint, a library function or a message. Use it before you write a new public interface or change one that has callers."
license: MIT
metadata:
  version: "1.1"
---

# API design

An interface is easy to add and hard to take back. Callers build on what it does, not on what you meant.

1. **Start with the caller.** Write the two or three calls you expect, as the caller would write them. If they read badly, change the interface, not the example.
2. **Follow what is there.** Look at two similar interfaces in the project and use the same names, order, error form and paging. This wins over the style advice below. **For HTTP, read `references/http.md` before you choose methods, status codes or paging.**
3. **Say what goes wrong.** List each way a call fails. Give every one a stable code the caller can act on; the text may change.
   ```
   { "error": "Something went wrong" }                                  wrong
   { "code": "coupon_expired", "message": "The coupon ended on 3 May" } right
   ```
   Do not put a secret, a path or a stack trace in an error.
4. **Check at the edge.** Refuse what does not fit: size, type, range, who is asking, and whether this object is theirs. Behind that point the code may trust it.
5. **Choose the fields you give back by hand.** The whole database row also publishes the next column somebody adds.
6. **Give every list an end:** a page size with a maximum, and a fixed order. A list without one works until a customer has 50,000 rows.
7. **Make values clear.** Times with a zone. Money in its smallest unit or as text, with the currency. Long numeric ids as text, because JavaScript rounds them. Say what "missing", `null` and empty each mean.
8. **Make a repeat safe.** Say what happens when the same call arrives twice. A call that creates or pays for something needs a key the caller chooses.
9. **Keep the callers you have.** Adding an optional field to an answer is mostly safe. These break somebody:
   - removing or renaming a field, or changing its type or meaning;
   - a new required input, or a stricter check on an old one;
   - another default, order or page size;
   - a new value in a fixed list of states;
   - `null` where there was always a value.

   Add the new one next to the old, move the callers, see in the logs that nobody uses the old one, then remove it.
10. **Test the contract.** One test for each success and each error code, through the public interface.

Stop and ask when a change breaks callers outside this project. The owner decides when it ends and who tells them.

Done when the calls from step 1 run as tests, each error has a code and a test, and the old callers' tests pass without a change.
