# macOS and Linux

macOS has BSD tools and a very old bash, 3.2.57. Linux usually has GNU tools; Alpine has BusyBox. A Mac with Homebrew may have GNU tools first in `PATH`, so test with full paths such as `/usr/bin/sed`.

Checked on macOS 26.6:

| GNU form | On a Mac | Works on both |
|---|---|---|
| `sed -i 's/a/b/' f` | Error, or takes the next word as a suffix | `sed -i.bak 's/a/b/' f` and then remove `f.bak` |
| `sed 's/a\+/x/'` | Matches nothing, no error | `sed -E 's/a+/x/'` |
| `sed 's/x/\U&/'` | Prints a plain `U` | `tr '[:lower:]' '[:upper:]'` or `awk` |
| `date -d '1 day ago'` | Error; the Mac form is `date -v-1d` | Pick by testing `date --version`, or use Python |
| `stat -c %s f` | Error; the Mac form is `stat -f %z` | `wc -c < f` |
| `grep -P '\d'` | Error | `grep -E '[0-9]'` |
| `mktemp x.XXXXXX.txt` | Creates a file with exactly that name, no random part; the second run fails | Put the `X`s last, or `mktemp -d` and any name inside it |
| `head -n -1` | Error | `sed '$d'` |
| `find -printf` | Error | `-exec` or `-print0` |
| `xargs -d '\n'` | Error | `tr '\n' '\0' \| xargs -0` |
| `du -b` | Error | `wc -c` for one file |
| `timeout`, `flock`, `tac`, `shuf`, `nproc`, `setsid` | Not installed | `getconf _NPROCESSORS_ONLN` for the CPU count; check the others with `command -v` and say what is missing |

These old warnings no longer hold on a current Mac: `readlink -f`, `realpath`, `sort -V`, `xargs -r`, `base64 -d`, `sha256sum` and `date +%N` work there. An older macOS may lack them.

Also different:

- `wc -l` pads its number with spaces on a Mac. Use it as `$(($(wc -l < f)))` when you compare text.
- `rsync` on a Mac is `openrsync`, with fewer options. `make` is 3.81.
- `echo -e` prints `-e` in `sh` on some systems. Use `printf`.
- The Mac file system usually ignores upper and lower case. `Readme.md` and `README.md` are one file there and two on Linux.
- `tar` on a Mac stores Mac attributes, which unpack as `._name` files on Linux. Pass `--no-mac-metadata` when you pack for Linux; GNU `tar` does not know this option.

## `#!/bin/sh`

`/bin/sh` is bash on a Mac and dash on Debian and Ubuntu, so a Mac hides bash-only code. Not in dash: `[[ ]]`, arrays, `source` (use `.`), `<( )`, `${x/a/b}`, `echo -e` as an option, `function name {`. `set -o pipefail` came with POSIX 2024: dash has it in Debian 13, but not in Debian 12 or on macOS.

## Commands you type yourself

The login shell on a Mac is zsh. A command that you run by hand may behave differently from the same line in a script:

- `for f in $files` does not split `$files` into words.
- A glob without a match is an error: `no matches found`. Quote patterns that belong to the program: `find . -name '*.log'`.
- Arrays start at 1.

When it matters, run it as `bash -c '…'` or put it in a file.
