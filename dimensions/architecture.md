# Architecture

Look at the codebase from above: module boundaries, state ownership,
dependency direction, public API surface and extension points.

## What to look for

- **Modules split by size.** One file should own one concept, roughly
  150 to 600 lines. Merge files that are only glue. Put a new feature
  in the module whose concept it extends, and keep fallback renderers
  in the module that already renders that output.
- **Leaky interfaces.** Public fields force the caller to maintain the
  child's invariants. Sibling files reaching into each other's
  internals usually mean one concept was split by line count. Ask how
  much of its callers would change if you replaced the module's insides.
- **Shared or scattered mutable state.** Each piece of state needs one
  owner. Other modules read through accessors and mutate through the
  owner's methods. A multi-step flow belongs in one module with one
  entry point.
- **Reverse or tangled dependencies.** Layers should point one way.
  SQL lives in the database layer, path layout in one place, and core
  logic stays free of UI formatting. A package owns its own files; a
  consumer does not hardcode a producer's cache layout.
- **Oversized public APIs and narrow extension slots.** Question public
  functions with a single caller, wrappers superseded by a simpler
  primitive or config setter, and narrow one-off hooks when a uniform
  data list would serve core and extensions alike.
- **Frameworks built before a second user.** Roles, leases, disposer
  closures and plugin registries must earn their weight. Replace a
  one-caller framework with the simplest mechanism that works.
- **Facts stored twice that can drift.** Two queries or two tables
  encoding the same rule will eventually disagree. Keep one source of
  truth when copies can drift.

## Scan entry points

1. List every source file with its line count and responsibility.
2. List exported symbols and grep both this repo and sibling repos for
   their callers. Flag exports with zero or one caller.
3. Map imports or requires across modules to spot cycles or upward
   dependencies.
4. List global or shared mutable variables and check which modules
   write to them.

## Leave alone

- Hooks, events or extension points that multiple external packages
  already subscribe to.
- Mechanisms that protect data integrity or measurable performance
  (transactions, caches, locks, isolated hook runners).
- Pure conventions such as display order or key grouping. State the
  rule in a comment; do not add enums, registries or sort logic just to
  enforce tidiness.
- Fixed protocol or file-format literals repeated in two places that
  cannot drift. Merging them costs the reader a jump for no gain.
