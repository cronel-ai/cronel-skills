---
name: commit-message
description: Splits work into small commits and writes a message that says why. Use it when you commit or when you describe a change for a pull request.
license: MIT
metadata:
  version: "1.0"
---

# Commit messages

1. Read the project's last ten commits and its contribution rules. Their form wins over this one.
2. One commit is one reason to change. Moving code and changing what it does are two commits. Each one builds and passes its tests.
3. The first line says what the change does, in the imperative, in at most 72 characters, without a full stop.
4. Leave a line empty. Then say why: what was wrong or missing, and what a reader would not see in the diff. Leave this part out when the first line says it all.
5. Name what callers must do when the change breaks them.
6. Look at the staged diff before you commit. No secret, no debugging line, no file that is not part of the change.
