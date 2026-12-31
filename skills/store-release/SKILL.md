---
name: store-release
description: Prepares an app for the App Store and Google Play, from version numbers and signing to review notes and a staged roll-out, and leaves the submission to the person. Use it when a mobile app has to be released, or when a build or a version was rejected.
license: MIT
metadata:
  version: "1.1"
---

# Store release

A bad release cannot be taken back from the phones that have it. So prepare everything, check it as a reviewer would, and let the person decide each step that others can see.

**Nothing goes out without a yes.** Uploading a build, sending a version to review, releasing it, raising the percentage, changing prices or the store page: say what will happen, in which store, with which version, and who will see it. Wait for the answer. A yes for a test build is not a yes for the public release.

1. **Look up today's rules** at the stores; they change often. Before you build or fill in anything, read `references/app-store.md` or `references/google-play.md`: dates and limits as of the end of 2026.
2. **Set the numbers.** Find the highest build number in both stores, not only in the repository, and go above it. On Google Play a used number is gone for good, even when that build was never released. Check who owns the number: with `appVersionSource: "remote"`, EAS ignores the values in the app config.
3. **Build the version you will submit** from a commit that is written down, with production settings. Then look inside: server address, no test keys, no development menu, right name and icon.
4. **Test that build,** installed through TestFlight or the internal test track. Install it over the current store version, with real old data. Purchases, push, links and sign-in with another service often work only there.
5. **Keep the files that explain crashes** (dSYM, `mapping.txt`, source maps) for this exact build, and check that one test crash is readable.
6. **Prepare what the reviewer needs:** an account that works without a code sent to a phone, the way to anything hidden, a server that stays on. Write it as steps.
7. **Compare the declarations with the code.** Data forms, permission texts and the privacy policy have to match what the app and its SDKs really send. A new SDK since the last release means new answers. The person confirms them; do not guess.
8. **Plan the roll-out before you ask for it:** start small, name the number that stops it (crash-free sessions, sign-ins, payments), who looks and when. Keep the old server interface working, because old versions live for months.

Stop and ask when a signing key is missing, a form asks for a legal statement, or the only way forward is a new key or a new app entry.

Done when the person has a list with version, build number, commit, test results, review notes and open questions, and has said yes or no to each step that leaves the machine.
