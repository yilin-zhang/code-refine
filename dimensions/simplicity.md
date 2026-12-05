# Simplicity

Cut code that does not earn its weight: bloated payloads, thin
wrappers, dead code, duplicate work, flag sprawl and unnecessary
machinery.

## What to look for

- **Bloated return payloads.** Dicts, plists, structs or JSON objects
  packed with keys nobody reads (such as `timestamp`, `meta` or
  `status` added "just in case"), redundant or derivable keys (`items`
  next to `count`, `ok` next to `status`, `path` next to `filename`),
  or result envelopes (`{"ok": True, "result": x, "error": None}`)
  around a plain value or error path.
- **Thin wrappers and step-fragmented pipelines.** A private helper
  that only forwards a call, is a line or two used once or twice, or
  slices a short sequential flow into one-use `_prepare` / `_transform`
  / `_finalize` functions passing half-built dicts makes the reader
  jump for nothing. Two names for the same operation should become one.
- **Boolean-flag and pass-through sprawl.** Functions taking several
  boolean switches that are rarely flipped or mutually exclusive, or
  fake config parameters threaded through multiple layers when every
  caller passes the same default.
- **Dead weight.** Uncalled functions, unread struct or record fields,
  unused imports or requires, ghost helpers left behind after an
  earlier rewrite, and optional arguments no caller ever passes.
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

1. For every function returning a dict, plist, JSON map or custom
   result record, list every key it populates and grep callers to check
   which keys are actually read and which duplicate another key.
2. Run the language's thin-helper scanner if one exists in
   `languages/<lang>/` (for example `elisp-thin-defuns.el`). Also look
   for single-use private helpers that only split one linear flow.
3. Scan function signatures for boolean parameter clusters and optional
   parameters that every call site leaves at default.
4. Check every module's imports, requires and constants for unused
   entries, and grep for fallback literals inside functions (`or opt
   "default"`, `opt ?? "default"`).
5. Compare helpers across modules for copy-pasted logic or
   reimplemented standard library calls.
6. List every cache, snapshot, dirty flag or dedup check in the module
   and ask what happens if you recompute directly. Drop any whose saved
   cost is negligible next to the state and invalidation code it adds.

## Leave alone

- Named callbacks (hooks, advice, timers, process sentinels) that need
  a symbol for removal or readable diagnostics.
- Layer boundary functions (SQL queries, subprocess calls, file format
  encoders and decoders), even with a single caller.
- Test seams stubbed at the boundary (prompts, clock, network).
- Helpers with a clear standalone concept reused across call sites, or
  that isolate an independent subproblem.
- Public API wrappers that provide a clean external entry point, and
  payload fields that are part of a documented external schema.
- Caches or guards backed by real cost or correctness (expensive I/O,
  repeated DB scans, preserving shuffle order across redraws).
