---
name: release-notes
description: Writes release notes for the people who use the product, from the changes that are really in the release, with breaking changes and what to do about them first. Use it when a version is about to go out, for a changelog entry, or for the "what's new" text in an app store.
license: MIT
metadata:
  version: "1.0"
---

# Release notes

The reader wants to know two things: does this concern me, and do I have to do something?

1. **Find the exact range,** from the last version people received to the one going out:
   ```sh
   git describe --tags --abbrev=0
   git log --first-parent --oneline v1.4.0..HEAD
   ```
   A tag is not always a release. Check what was really published.
2. **Read the changes, not only their titles.** Titles promise things the diff does not hold. Leave out:
   - what was added and taken back within the range;
   - what sits behind a flag that is off;
   - a fix for a bug no released version had;
   - refactoring, tests and build changes, unless the reader notices them.
3. **Look for breaking changes yourself.** Authors often do not mark them. Compare what others rely on, `git diff v1.4.0..HEAD -- <public files>`: exports, routes, command options, setting names, default values, file formats, the lowest supported system or runtime version.
4. **Decide who reads it.** People in the app, developers who call the API and those who run the server need different texts. Do not mix them in one list.
5. **Say what it means for the reader,** in the words the product uses:

   | From the commit | For the reader |
   |---|---|
   | Refactor ExportService to use streams | Exports with more than 50,000 rows no longer stop halfway. |
   | Add `timezone` param | You can now choose the time zone of a report. Until now it was always UTC. |

6. **Breaking changes come first,** each with four parts: what stops working, for whom, what to do instead (with a line before and after), and until when the old way works. List what is deprecated too, so that people can prepare.
7. **Security fixes:** name the affected versions and say plainly that an update is needed. Leave out how to exploit it, and ask the person when it may be published.
8. **Keep to the form and the limits:** the project's earlier notes and version rules. App Store: 4,000 characters. Google Play: 500 per language, and no advertising. In a small space, two real improvements beat "bug fixes and improvements".
9. **Check every line against a change** you can point to. No number, speed-up or date that nobody measured or decided.

**Stop and ask** before you publish, create a tag or change notes that are already out.

Hand over the notes with a second list, only for the person: the changes you left out and why. They may know that one of them matters.

Done when every line can be traced to a change, and a reader with the old version knows what to do.
