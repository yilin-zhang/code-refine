# Refactoring Bash and POSIX sh

Notes that apply only to Bash and POSIX sh.

## Tools

- **Run ShellCheck on every changed script.** Fix warnings directly, and
  disable a rule only with a comment stating why.
- **Check non-trivial flags against `--help` or man pages.** AI-written
  scripts often mix GNU and BSD options (`sed -i`, `date -d`,
  `readlink -f`, `stat -c`, `grep -P`) that differ or are missing on
  macOS.

## Error and guard patterns

Search for `set -e`, `|| true`, `2>/dev/null`, `local `, and `$(`.
Scripts often treat `set -euo pipefail` as a complete safety net, though
it has holes you must check by hand:

- `-e` is disabled inside `if` and `while` conditions and on the left of
  `&&` and `||`, including functions called from those positions.
- `local x=$(cmd)` returns the exit status of `local`, which succeeds.
  Write `local x` on one line and `x=$(cmd)` on the next.
- Command substitutions ignore `-e` unless the script sets
  `shopt -s inherit_errexit` (Bash 4.4+).

## Idioms and structure

- Quote variable and command expansions (`"$var"`, `"$1"`, `"$(cmd)"`).
- Use `#!/usr/bin/env bash` when a script uses `[[ ]]`, arrays, or
  `local`, or stick to POSIX constructs under `#!/bin/sh`.
- Add `set -euo pipefail` in Bash scripts that otherwise continue past
  failed commands, alongside explicit checks for the holes above.
- Replace hardcoded log paths or fixed temp files with arguments, env
  vars, or `mktemp` cleaned up via `trap 'rm -f "$tmp"' EXIT`.
- Validate positional argument counts before using `$1` or `$2`, and
  print usage and errors to stderr.
- Keep stdout plain text without emojis, check marks, or ANSI colors.
