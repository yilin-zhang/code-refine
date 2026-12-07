# Architecture

Audit module boundaries, dependency direction, state ownership, and the
public API surface. Check the language guide for visibility and module
tools.

## What to look for

- **Modules split by size.** One file owns one concept. Merge glue-only
  files, and place a new feature in the module whose concept it extends.
- **Leaky boundaries.** Public internal fields or sibling files reaching
  into each other's internals force callers to maintain another module's
  invariants. Ask how many callers would change if you replaced a
  module's internals.
- **Scattered mutable state and config defaults.** Each piece of shared
  mutable state has one owner. Other modules read through accessors and
  mutate through the owner's API. Keep each domain rule and config
  default in one canonical definition so copies cannot drift.
- **Reverse or tangled dependencies.** Layers point one way. Keep
  storage, path layout, core logic, and presentation separate, and avoid
  hardcoding another package's internal layout.
- **Oversized public APIs.** Question exported symbols with zero or one
  caller, and one-off callback hooks where a uniform data list works.
- **Untyped cross-module contracts.** Replace sprawling untyped maps
  crossing module boundaries with a named type or struct.

## How to scan

1. List every source file with its line count and single responsibility.
2. List exported symbols and search this repo and sibling repos for
   callers. Flag exports with zero or one caller.
3. Map module imports or includes to spot cycles or upward dependencies.
4. List shared mutable state and config defaults, and trace which
   modules write to them or repeat the same rule.

## Leave alone

- Small files that own a clear, independent concept.
- Lightweight local maps or tuples carrying two or three obvious fields
  within one module.
- Extension points that multiple external packages subscribe to.
- Concurrency or integrity primitives (such as locks or transactions)
  enforcing cross-module invariants.
- Fixed protocol or file-format literals repeated in two places that
  cannot drift.
