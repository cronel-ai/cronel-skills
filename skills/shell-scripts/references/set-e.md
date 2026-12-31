# Where `set -e` does not stop the script

| Code | What happens | Write instead |
|---|---|---|
| `if deploy; then`, `deploy \|\| warn`, `deploy && x`, `! deploy` | `-e` is off for the whole body of `deploy`. A failure in its second line goes unnoticed and the third line runs | In such functions end each important line with `\|\| return 1` |
| `local x=$(cmd)`, also `export`, `readonly`, `declare` | You get the status of `local`, which is 0 | `local x; x=$(cmd)` |
| `x=$(first; second)` | `-e` is off inside `$( )`; only the status of `second` counts | `x=$(first && second)`; `shopt -s inherit_errexit` needs bash 4.4 |
| `done < <(cmd)` | The failure of `cmd` is never seen | Write `cmd` to a temporary file first, then read that |
| `cmd1 \| cmd2` | Without `pipefail` only `cmd2` counts | `set -o pipefail` |
| `cmd &` and later `wait` | A bare `wait` returns 0 | Keep each `$!` and run `wait "$pid"` for each |

## Where it stops and you did not expect it

- **`((n++))` when `n` is 0.** The value is 0, so the status is 1. Bash 4.1 and later stop here. Bash 3.2 on a Mac goes on, so the script passes on your machine and dies in CI. Write `n=$((n + 1))`.
- **`grep` with no match** returns 1. `|| true` also hides a real error, which is 2 or more:
  ```bash
  count=$(grep -c "$word" "$file") || { rc=$?; [ "$rc" -eq 1 ] || exit "$rc"; }
  ```
- **`big_output | head -1`** with `pipefail`: `head` leaves early, the first command is killed by SIGPIPE, and the pipe returns 141. The same happens with `grep -q`. Send the output to a file first, or let the first command limit itself (`git log -1`).
- **An empty array with `set -u`** is an "unbound variable" before bash 4.4. For bash 3.2 write `${items[@]+"${items[@]}"}`.
- **`[ -f "$x" ] && cp …` as the last line of a function** gives the function status 1 when the file is not there. Use `if`.

## Cleaning up

- A second `trap … EXIT` replaces the first one. Keep one cleanup function and add to it.
- In bash the `EXIT` trap also runs after Ctrl-C or `kill`. In dash it does not; there add `trap 'exit 130' INT` and `trap 'exit 143' TERM`.
- Nothing runs after `kill -9`. Do not rely on cleanup for correctness.
- To replace a file, write next to it and rename. A reader then sees the old file or the new one, never half of it:
  ```bash
  new=$(mktemp "$target.XXXXXX")
  make_content > "$new"
  mv -- "$new" "$target"
  ```
  `mktemp` creates the file readable only by you. Set the mode again when others need it.
- To stop two runs at once, `mkdir "$lock"` works everywhere: it succeeds for one of them only. `flock` is not on macOS.

## Other traps

- `[ -n $x ]` is true when `x` is empty. Quote it.
- `read` drops a last line that has no newline: `while IFS= read -r line || [ -n "$line" ]`.
- A glob without a match stays as text: `for f in *.log` runs once with `*.log`. Test `[ -e "$f" ] || continue`.
- `$((08))` is an error, since a leading zero means octal. In bash write `$((10#$month))`.
- `echo "$x"` treats `-n` as an option. For unknown text use `printf '%s\n' "$x"`.
- `dir=$(cd "$1" && pwd)` can print the path twice when `CDPATH` is set. Write `cd -- "$1" >/dev/null && pwd`.
