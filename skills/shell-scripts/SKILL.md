---
name: shell-scripts
description: Writes shell scripts that stop when a step fails, survive spaces in file names and run on both macOS and Linux. Use it when you write or change a .sh file, a git hook, a CI step or a long one-line command, or when a script works on one machine and fails on another.
license: MIT
metadata:
  version: "1.0"
---

# Shell scripts

By default a shell walks past a failed step and reads a missing value as empty text. Write the script so that it stops, and run it on the oldest shell it has to support.

1. **Choose the shell.** Follow the scripts already in the project. `#!/bin/sh` is dash on Debian and Ubuntu, so no arrays and no `[[ ]]`. `#!/usr/bin/env bash` may still find bash 3.2 on a Mac, which has no `mapfile`, `declare -A`, `${x,,}` or `wait -n`. When the script needs nested data or JSON work, suggest the project's main language.
2. **Start with this:**
   ```bash
   #!/usr/bin/env bash
   set -euo pipefail
   tmp=$(mktemp -d)
   trap 'rm -rf -- "$tmp"' EXIT
   ```
   `set -e` has large holes: it is off inside any function called from an `if`, `&&` or `||`. Read `references/set-e.md` before you count on it.
3. **Quote every expansion. Keep a list of arguments in an array:**
   ```bash
   opts='--exclude "my dir"'; tar $opts …           # wrong: splits into three words
   opts=(--exclude "my dir"); tar "${opts[@]}" …    # right
   ```
4. **Never read file names from `ls` or an unquoted `$(find …)`:**
   ```bash
   while IFS= read -r -d '' file; do
     process "$file" </dev/null
   done < <(find "$dir" -name '*.log' -print0)
   ```
   With `find … | while`, variables set in the loop are gone after it. Without `</dev/null`, a command such as `ssh` swallows the remaining names.
5. **Delete safely.** Print what would go and ask first. Then guard each variable, so that an empty one stops the script: `rm -rf -- "${build_dir:?}/cache"`.
6. **Arguments.** Reject unknown options with a message on stderr and exit code 2. Offer `--dry-run` when the script deletes, uploads or sends. Take secrets from the environment or stdin; arguments show up in `ps`.
7. **Moving between macOS and Linux:** `sed -i`, `date -d`, `stat -c`, `grep -P`, `mktemp` with a suffix and `timeout` differ or are missing. The forms that work on both are in `references/mac-and-linux.md`.

Check it:

- `bash -n script.sh`, then `shellcheck script.sh`. Fix the finding; silence one only with a comment that says why. If shellcheck is not installed, say so.
- Run it with no arguments, with a path that has a space, and with a step in the middle that fails.
- On a Mac, run it once with `/bin/bash`, and a `#!/bin/sh` script with `/bin/dash`.

Done when the failing step gives a non-zero exit code, the temporary files are gone, and you have shown both.
