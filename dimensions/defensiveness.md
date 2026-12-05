# Defensiveness

Audit every explicit error, catch block, type predicate, nil check,
compatibility fallback and defensive copy. Validate once at the
boundary, then trust internal invariants and let real bugs surface.

## What to look for

- **Redundant explicit errors.**
  - Type checks that the language or the next line already performs
    (for example checking `integerp` right before `format "%d"`, or
    checking `listp` right before iterating).
  - Mode or context guards repeated across commands that are already
    scoped to that mode or keymap.
  - Errors guarding states the lifecycle cannot produce, or conditions
    that a downstream write layer already rejects before mutating data.
  - Errors protecting against contradictory user edits (such as
    removing a built-in column while keeping a custom keybinding to
    it).
- **Phantom backward compatibility.** Fallback chains, legacy aliases,
  dual-format parsers or deprecated wrappers written for old schemas or
  callers that do not actually exist.
- **Swallowed errors and silent skips.**
  - Catch-all handlers, `ignore-errors`, or `try`/`except` blocks that
    log a warning or return a placeholder (`nil`, `""`, `0`, `[]`) on
    failure.
  - Type predicates (`functionp`, `integerp`, `stringp`) used as `if`
    guards on config or callback values, silently skipping when a
    caller passes the wrong type.
  - Type-escape hatches and suppressions (`as any`, `# type: ignore`,
    `#[allow(dead_code)]`, unchecked casts), sleeps or retries that
    hide the root cause.
- **Cross-layer re-checks, dead branches and pointless copies.**
  - Values already normalized on write (trimmed, single-line, parsed
    into an enum or keyword) being normalized or checked again on read
    or render.
  - Branches handling states the writer can no longer produce, or nil
    checks on values that are always non-nil (such as the directory of
    an absolute path).
  - **False-safety nil checks.** Guarding one expression with
    `(and x (fetch x))` when the next line crashes on nil anyway.
  - Defensive copies (`copy.deepcopy`, `list(...)`, `copy-sequence`) on
    collections nothing mutates, or redundant conversions (`str(x)`,
    `set(x)`) on values already of that type.
- **Speculative recovery machinery.** Rollbacks, compensating writes
  and alternate fallback paths added for hypothetical failures in a
  small tool, with no real failure mode behind them.

## Scan entry points

1. Grep every explicit error form (`error`, `user-error`, `signal`,
   `raise`, `throw`, `panic!`, `assert`). For each hit, ask what
   happens on the next line if the guard is deleted.
2. Grep every error handler (`condition-case`, `ignore-errors`, `try`,
   `except`, `catch`, `.ok()`, `.unwrap_or`). Verify each handles a
   named failure mode with a clear recovery action.
3. Grep type predicates, runtime guards and escape hatches (`stringp`,
   `integerp`, `functionp`, `isinstance`, `hasattr`, `derived-mode-p`,
   `buffer-live-p`, `boundp`, `as any`, `type: ignore`, `noqa`,
   `allow(dead_code)`).
4. Grep copy and conversion calls (`deepcopy`, `copy-sequence`,
   `clone`, `list(`, `str(`) and check whether the target is ever
   mutated or can have another type.
5. Trace normalized fields from write boundary to read and UI layers to
   find repeated normalization and legacy fallbacks.

## Leave alone

- Real external input boundaries: interactive prompts, user-written
  DSLs or batch files, corrupted or truncated files on disk, and
  network responses.
- Checks that prevent silent math errors or silent data corruption
  (out-of-range schedule options, parameter vector length, existence
  checks before an `UPDATE` that would otherwise affect zero rows and
  still emit events).
- Copies required before an in-place destructive operation (such as
  Elisp `sort` or `delete`, or Python `.sort()`) to avoid mutating a
  caller's collection.
- Real asynchronous or external lifecycle boundaries (timers, window
  resize hooks, cleanup after a user callback that may close the
  resource).
- Error handlers with an explicit contract: transaction rollbacks,
  temp-file cleanup, and hook runners that isolate failing subscribers.
- Legacy data paths when old data actually exists on disk and is still
  read. Verify before deleting.
