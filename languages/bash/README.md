# Refactoring shell scripts

Notes that only apply to Bash and POSIX sh.

## Tools

- **ShellCheck** on every changed script. AI-written scripts rarely pass
  clean. Fix the warnings. Disable one only with a comment that says why.

## Patterns to remove

| Pattern | Replace with |
|---|---|
| Unquoted `$var`, `$1`, `$(cmd)` | `"$var"`, `"$1"`, `"$(cmd)"` |
| `#!/bin/sh` on a script that uses `[[ ]]`, arrays or `local` | `#!/usr/bin/env bash`, or POSIX constructs |
| A script that keeps going after a failed command | `set -euo pipefail` in Bash, plus the checks below |
| Absolute paths baked in (`/var/log/app.log`), fixed temp or lock files (`/tmp/x.lock`) | paths from arguments or the environment, relative to `"$(dirname "$0")"`; `mktemp` with `trap 'rm -f "$tmp"' EXIT` |
| `$1` and `$2` used with no check | check the count and print a usage line to stderr |
| Emoji, check marks and ANSI colours in output | plain text; errors to stderr |

## Where `set -e` does not help

Models treat `set -euo pipefail` as a safety net. It has holes.

- It is off inside `if` and `while` conditions and on the left of `&&`
  and `||`, and so for every command in a function called from there.
- `local x=$(cmd)` returns the status of `local`, which succeeds. Write
  `local x; x=$(cmd)`.
- Command substitution does not inherit `-e` unless the script sets
  `shopt -s inherit_errexit` (Bash 4.4+).

Check the status of commands in those positions by hand.

## Flags that do not exist

Agents invent command options and mix up GNU and BSD tools. `sed -i`,
`date -d`, `readlink -f`, `stat -c` and `grep -P` behave differently or
are missing on macOS. Check every non-trivial flag against `--help` or
the man page on the platforms the script targets.
