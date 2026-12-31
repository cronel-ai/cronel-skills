---
name: stay-in-scope
description: Keeps a change to what was asked, and turns everything else you notice into a note instead of an edit. Use it when you fix or change something inside existing code, above all in a small task, a shared file or a repository you do not own.
license: MIT
metadata:
  version: "1.0"
---

# Stay in scope

Every extra line has to be reviewed, tested and possibly taken back by someone who did not ask for it. Notice everything. Change only what the task needs.

1. **Draw the line first.** Write one sentence: "This changes X so that Y." Name the files you expect to touch.
2. **Before each edit outside that line, ask:** does the task fail without it?
   - Yes: do it, and mention it in the report.
   - No: write it on a list, with file, line and one sentence. Go on.
3. **Do not add what nobody asked for:** an option, a setting, a fallback, a new layer "for later", a second language of the interface, a document that explains your change, a new package for ten lines of code.
4. **Leave alone:** formatting of lines you did not need to change, names you would have chosen differently, comments of others, the versions of packages, files that a tool generates.
5. **When the task turns out larger than it looked,** stop at that moment. Say what you found, and offer the small version and the large one. Do not decide it by building the large one.
6. **Read the diff as its reviewer.** For each hunk, point to the part of the request it serves. Take out every hunk that has none. `git diff --stat` shows at a glance when a small task touched many files.
7. **Hand over the list** of what you noticed: at most five points, the most harmful first. A security hole or a risk of losing data goes at the top of your report, not on the list.

The opposite mistake counts as well. If the request says "everywhere", or the same error sits in three more places that the request clearly means, then all of them are in scope.

Done when every hunk in the diff belongs to a sentence in the request.
