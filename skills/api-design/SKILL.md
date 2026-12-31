---
name: api-design
description: "Designs or changes an interface other code calls: an HTTP endpoint, a library function or a message. Use it before you write a new public interface or change one that has callers."
license: MIT
metadata:
  version: "1.0"
---

# API design

1. **Start with the caller.** Write the two or three calls you expect, as the caller would write them. If they read badly, change the interface, not the example.
2. **Follow what is there.** Look at two similar interfaces in the project and use the same names, order, error form and paging.
3. **Say what goes wrong.** List each way a call fails. Give every one a stable code the caller can act on. Do not put a secret, a path or a stack trace in an error.
4. **Check at the edge.** Refuse what does not fit where it comes in: size, type, range and who is asking. Behind that point the code may trust it.
5. **Make a repeat safe.** Say what happens when the same call arrives twice. A call that creates or pays for something needs a key the caller chooses.
6. **Keep the callers you have.** Adding an optional field is safe. Removing, renaming or changing the meaning of one is not: add the new one, move the callers, then remove the old one.
7. **Test the contract.** One test for each success and each error code, through the public interface.
