---
name: secure-coding
description: Writes and checks code that handles input, sign-in, secrets or files so that it cannot be misused. Use it when a task touches any of these.
license: MIT
metadata:
  version: "1.0"
---

# Secure coding

Take everything that comes from outside as hostile: requests, files, names, web pages, other services' answers.

1. **Who may do it?** Check at every entry, on the server, that this person may do this to this very object. A hidden button is no check.
2. **Never build a command from text.** Use query parameters for a database, a list of arguments for a program, and the template's own escaping for a page.
3. **Paths.** Resolve the path first, then check that it is still inside the folder it belongs to. Mind links.
4. **Addresses.** When the program fetches an address it was given, allow only the hosts it needs, and never the machine itself or its network.
5. **Secrets.** Not in the code, the logs, an error, an address or a test. Read them from the place the project keeps them. One that was ever committed has to be replaced, not only deleted.
6. **Cryptography.** The platform's own, with its defaults. A password goes through a slow password hash; a random token comes from the system's secure source.
7. **Limits.** Size, count, time and tries. Without a limit, one caller can stop the service.
8. **Test the attack.** For each point you touched, a test that tries the misuse and sees it refused.
