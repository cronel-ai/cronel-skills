---
name: go-live
description: Takes an app that works on your machine to a real address, with its own secrets, a domain, working email, a backup that was tried and a limit on what it can cost. Use it when someone wants to launch, host or publish an app for the first time, connect a domain, or worries about the cloud bill.
license: MIT
metadata:
  version: "1.0"
---

# Go live

The first release is different: accounts, names and money come into it, and nobody has ever gone back yet.

1. **Split the work first.** Some steps only the person can do: open accounts, buy the domain, enter card data, accept terms, type passwords and codes. You do none of these, even when you could. Write them down as a list in the right order, each with what you need afterwards, such as the name of the project. Never ask for a password or a card number. Prepare everything else.
2. **Keep what is already chosen.** If nothing is, propose one host that fits, with its price at today's use and at ten times that. Look the price up now, not from memory. Before you propose a paid service, read `references/costs.md`.
3. **Know what gets published.** Uploading a folder can publish `.env`, database dumps and notes. Build into a folder of its own and publish only that. Then ask for such a file on the real address. Count its settings, do not print them:
   ```sh
   curl -sS https://app.example.com/.env | grep -cE '^[A-Z_]+='   # must be 0
   ```
4. **Give production its own secrets.** The person types them into the host's settings. On some hosts, such as Vercel, a changed value reaches only the next deploy. Values built into browser code stay until the next build.
5. **Replace every test twin.** Payment, email and login providers keep test and live apart. The live side needs its own keys, products, webhook address, signing secret and return addresses.
6. **Domain and email:** before you change a DNS record or send the first message, read `references/domain-and-email.md`.
7. **Try the backup.** Find out whether this plan makes any. Restore one into an empty database and compare the number of rows.
8. **Release on the host's own address first,** then connect the domain. Write down how to go back and try it once, while nobody is using the app (`safe-deploy` skill).
9. **Notice when it is down:** a check from outside that asks for a real page and reaches a person.

**Stop and ask** before the first public release, each DNS change, anything that costs money, and the first message to real users. A privacy notice, an imprint and terms are questions for a lawyer; say which ones are missing.

Done when a stranger's path works on the real address, in a private window and on a phone: sign up, get the email, use the app, reset the password, pay if there is something to pay. And when the backup came back, going back was tried, and the person knows the highest bill that can come.
