---
name: privacy-basics
description: Maps which personal data a feature collects, why, where it goes, who sees it and how long it stays, and builds deletion and export that really work. Use it when you add a form field, profile, analytics, logging, an outside service or a delete-account button.
license: MIT
metadata:
  version: "1.1"
---

# Privacy basics

This is not legal advice. The skill collects the facts and builds what was decided. Which law applies, on what legal ground data is used, the wording of consent and contracts with other companies are questions for a lawyer.

1. **Draw the data map from the code.** One row per field: *what, why, where stored, who sees it, kept until, how it is deleted.* Read the schema, then the places people forget: request logs, error tracker, analytics events, email and chat tools, search index, cache, exports, backups, prompts sent to a language model.
   Personal data is more than a name. An IP address, a device id, a location, free text and an internal customer number count when they lead back to a person. A hash of an email address still does.
2. **Remove what has no "why".** The safest field is the one you do not ask for: "over 18" instead of a birth date, a country instead of an address.
3. **Give every row an end.** A date nobody enforces is a wish. Write the job that deletes, and check that it runs (`background-jobs` skill).
4. **Log and track by allowlist.** Name the fields that may leave; do not list the ones to hide. Look for email addresses and tokens in URLs, and for tools that record forms or screens by default. Open the network tab and read what is sent, also before the person has agreed to anything.
5. **Treat a new outside service as a decision.** Note which data it gets, in which country, for how long, and whether it can delete one person through an API. Then ask.
6. **Build deletion and export** with `references/delete-and-export.md`. A flag `deleted = true` is not deletion.
7. **Never copy production data** to a laptop, a test system or a bug report. Replacing names is not enough: free text and rare combinations still point to someone. Make test data up (`test-data` skill).

Stop and ask before you store data about health, religion, politics, sexuality, children, fingerprints or faces, exact location or identity documents, and before data gets a new purpose.

Hand over: the data map, the open questions for the lawyer in one list, and what you did not look at.

Done when every stored field has a row and an end date, and a test account can be exported and deleted everywhere on the map.
