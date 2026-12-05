# Simplicity

Cut code that does not earn its weight: thin wrappers, dead code,
duplicate work, hand-rolled standard library logic and unnecessary
machinery.

## What to look for

- **Thin private helpers and forwarding ladders.** A private function
  that only forwards a call, or is a line or two used once or twice,
  forces the reader to jump for nothing. Two names for the same
  operation should become one.
- **Dead weight.** Uncalled functions, unread struct or record fields,
  unused imports or requires, compatibility shims nobody uses, and
  optional arguments no caller ever passes.
- **Duplicate logic and redundant work.** A second implementation of a
  helper that already exists in the repo or standard library. Repeated
  database queries, file reads or string checks along the same call
  path.
- **Heavy control flow and constant ceremony.** A multi-way branch with
  one test and a fallback is an `if`. Named constants or lookup tables
  for fixed format strings add indirection without preventing drift.
- **Defaults buried in function bodies.** Put defaults on the option or
  config field itself (such as a relative path resolved against the
  base directory), and drop options that only repeat a core setting.
- **Premature micro-optimizations and cheap-work caches.** Extra
  caches, dirty flags, dedup snapshots or invalidation hooks whose only
  job is skipping work that is already cheap. Recomputing beats carrying
  extra state and lifecycle logic unless the work is measurably heavy or
  skipping it is required for correctness.
- **Rarely used features carrying heavy code.** When a feature adds
  disproportionate code for rare use, propose deleting it and state
  what is lost so the user can decide.

## Scan entry points

1. Run the language's thin-helper scanner if one exists in
   `languages/<lang>/` (for example `elisp-thin-defuns.el`). Judge
   every row.
2. Check every module's imports or requires after scanning for unused
   symbols.
3. Grep for fallback literals inside functions (`or opt "default"`,
   `opt ?? "default"`) that belong on the option definition.
4. Compare similar helpers across modules for copy-pasted logic or
   reimplemented standard library calls.
5. List every cache, snapshot, dirty flag or dedup check in the module
   and ask what happens if you recompute directly. Drop any whose saved
   cost is negligible next to the state and invalidation code it adds.

## Leave alone

- Named callbacks (hooks, advice, timers, process sentinels) that need
  a symbol for removal or readable diagnostics.
- Layer boundary functions (SQL queries, subprocess calls, file format
  encoders and decoders), even with a single caller.
- Test seams stubbed at the boundary (prompts, clock, network).
- Real steps of about ten lines or more, and semantic accessors reused
  across several call sites.
- Public API wrappers that provide a clean external entry point.
- Caches or guards backed by real cost or correctness (expensive I/O,
  repeated DB scans, preserving shuffle order across redraws).
