# Simplicity

Cut code, payload fields, abstractions, and state that do not earn their
weight. Check the language guide for thin-helper tools and idioms.

## What to look for

- **Bloated return payloads.** Return maps or structs carrying unread
  keys, derivable fields sitting beside their source, or wrapper
  envelopes around a plain value or error path.
- **Thin wrappers and fragmented pipelines.** Private one-line
  forwarders, duplicate names for the same operation, or a short linear
  flow sliced into single-use prepare, transform, and finalize helpers.
- **Dead private code and flag sprawl.** Uncalled internal functions,
  unread fields, unused module imports, optional arguments every caller
  leaves at default, leftover debug output, and clusters of rarely
  flipped boolean switches.
- **Duplicate logic and premature abstractions.** Reimplemented helpers
  that already exist in the repo or standard library, single-user
  interfaces or frameworks, and parallel dispatch ladders for a small
  closed set.
- **Cheap-work caches.** Caches, snapshots, or dirty flags guarding work
  that is already cheap to recompute.

## How to scan

1. For every function returning a map or custom struct, list its keys
   and check callers to see which keys are read and which duplicate
   another key.
2. Run any thin-helper scanner in the language guide, and inspect
   single-use private helpers that only split one linear flow.
3. Scan function signatures for boolean switch clusters and unused
   optional parameters, and audit module imports, private helpers, and
   debug calls for dead entries.
4. Compare helpers across modules for duplicated logic, and inspect
   every cache, snapshot, or dirty flag against the cost of recomputing.

## Leave alone

- Public API pruning (owned by `dimensions/architecture.md`) and
  documented external payload schemas.
- Named callbacks required for removal, registration, or readable
  diagnostics.
- Layer-boundary functions (storage queries, subprocess wrappers, format
  encoders and decoders), even with a single caller.
- Test seams stubbed at external boundaries (see `dimensions/tests.md`).
- Standalone helpers reused across call sites or isolating an
  independent subproblem.
- Caches or guards backed by measurable I/O cost or correctness.
