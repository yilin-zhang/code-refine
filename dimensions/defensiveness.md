# Defensiveness

Validate once at real boundaries, trust internal invariants, and let
bugs fail loudly. Check the language guide for concrete error, guard,
and suppression patterns to search for.

## What to look for

- **Redundant guards and type checks.** Checks that the language, the
  next line, or a downstream write layer already performs, partial
  missing-value guards when the next line still fails on missing input,
  and guards on states the lifecycle cannot produce.
- **Avoidable and premature errors.** Early errors raised for
  completeness in intermediate branches when falling through reaches a
  natural default or terminal failure, unreachable assertions added only
  for control flow, and errors eliminated upfront by a lightweight,
  ergonomic design (such as filtering invalid choices before prompting
  or using an obvious configured default).
- **Swallowed errors and silent skips.** Catch-all handlers that log a
  warning and return an empty placeholder, runtime type checks used as
  conditionals to skip bad config or callbacks silently, and compiler or
  linter suppressions that hide a root cause.
- **Cross-layer re-checks and pointless copies.** Values normalized at
  the write boundary checked or normalized again on read, and copies or
  conversions of collections that nothing mutates.
- **Phantom compatibility and speculative recovery.** Fallback chains,
  legacy aliases, dual parsers, or rollback paths written for old
  schemas, callers, or failure modes that do not exist.

## How to scan

1. Search for explicit error calls using the language guide. For each
   hit, check whether deleting the guard lets a later line or branch
   fail cleanly, or whether a small design tweak removes the error path
   altogether.
2. Search for error handlers and suppressions. Verify each handler
   catches a specific failure mode with a real recovery action.
3. Search for runtime type checks, defensive copies, and conversions.
   Check whether the value can actually hold another type or be mutated.
4. Trace normalized fields from write boundary to read and display
   layers to spot repeated normalization and phantom fallbacks.

## Leave alone

- Real external input boundaries (interactive prompts, user-written
  configs or batch files, untrusted files on disk, and network
  responses).
- Checks preventing silent math errors or silent data corruption
  (out-of-range parameters, existence checks before writes that silently
  succeed on missing targets).
- Copies required before an in-place destructive operation to protect a
  caller's collection.
- Real asynchronous or external lifecycle boundaries (timers, resize
  callbacks, cleanup after a callback that may close the resource).
- Error handlers with an explicit contract (transaction rollbacks,
  temp-file cleanup, and event dispatchers isolating failing
  subscribers).
- Legacy data paths when old data still exists on disk and is read.
- Error paths whose avoidance would require heavy machinery or would
  silently hide a real failure with a guessed value.
