| Claim | Source | Version | Checked |
|---|---|---|---|
| Where `set -e` is ignored: conditions, `&&`, `\|\|`, `!`, and every command inside a function called from there | https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html | bash 5.3 manual; tried on 3.2.57 | 2026-12-31 |
| `((` and `[[` obey `set -e` since bash 4.1; bash 3.2 goes on | https://tiswww.case.edu/php/chet/bash/CHANGES | 4.1-alpha entry; tried on 3.2.57 | 2026-12-31 |
| `inherit_errexit` exists since 4.4; command substitution turns `-e` off | https://tiswww.case.edu/php/chet/bash/CHANGES | 4.4-rc1 entry; tried on 3.2.57 | 2026-12-31 |
| Expanding an empty array under `set -u` is no longer an error since 4.4 | https://tiswww.case.edu/php/chet/bash/CHANGES | 4.4-rc2 entry; tried on 3.2.57 | 2026-12-31 |
| No `mapfile`, `declare -A`, `${x,,}`, `wait -n` in the bash of macOS | tried with `/bin/bash` | 3.2.57, macOS 26.6 | 2026-12-31 |
| `local x=$(false)`, lost failure in `< <( )`, 141 with `pipefail` and `head`, bare `wait` returns 0 | tried with `/bin/bash` | 3.2.57 | 2026-12-31 |
| The `EXIT` trap runs after TERM in bash and not in dash | tried with `/bin/bash` and `/bin/dash` | macOS 26.6 | 2026-12-31 |
| Every row of the macOS table, and the list of tools that are there now | tried with full paths (`/usr/bin/sed` and so on) | macOS 26.6 | 2026-12-31 |
| `--no-mac-metadata` | `man tar` on macOS | bsdtar 3.5.3 | 2026-12-31 |
| `pipefail` is in POSIX.1-2024 | https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html | Issue 8 | 2026-12-31 |
| dash documents `pipefail` in Debian 13, not in Debian 12; macOS dash refuses it | https://manpages.debian.org/trixie/dash/dash.1.en.html , https://manpages.debian.org/bookworm/dash/dash.1.en.html | 0.5.12-12 and 0.5.12-2 | 2026-12-31 |
| `grep -q` under `pipefail` is a known problem (SC2337); current version | https://github.com/koalaman/shellcheck/blob/master/CHANGELOG.md | 0.12.0 | 2026-12-31 |
| zsh does not split unquoted variables, stops on a glob without a match, counts arrays from 1 | tried with `zsh -f` | zsh of macOS 26.6 | 2026-12-31 |
