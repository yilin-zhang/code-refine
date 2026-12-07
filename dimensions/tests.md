# Tests

A test suite is code the user maintains forever. Keep tests that fail
when something real breaks, and cut tests that mirror internals or stub
away the behavior. Check the language guide's `Tests` section for runner
and stubbing conventions.

Never make a failing test pass by weakening its assertion, skipping it,
or special-casing its input in production code. If the spec says the
test is wrong, report that and update it as a separate step.

## When a test stays

A test stays only if it does at least one of these:

1. **Protects data.** Breaking it would lose or corrupt data silently
   (rollbacks, storage consistency, import validation, unsaved edits,
   path validation).
2. **Pins a public contract.** Callers depend on the shape (file
   formats, extension callbacks, public API outputs, on-disk naming,
   migrations, error types callers catch).
3. **Catches silent breakage.** Subtle breakage a user would not notice
   right away (date boundaries, limit accounting, rule precedence, undo,
   two views of one state staying in sync).

A module with no tests is fine when nothing in it meets these bars.

## What to look for

- **Internal steps and implementation mirrors.** Unit tests for private
  normalizers or helpers already covered by a behavior test, or
  assertions checking internal wiring and flag assignments.
- **Self-confirming and over-stubbed tests.** Expected values computed
  by the code under test, symmetric round trips that hide matching bugs,
  or tests that stub out lookup, validation, and storage until only
  trivial glue remains.
- **Low-value checks.** Cosmetic display details that lose no data,
  style or ordering conventions (document those in a comment), and
  dedicated tests for trivial one-line early returns.

## How to scan

1. Measure baseline test count, lines per file, and run time.
2. Read every test file and fixture helper to spot duplicate coverage
   and unused helpers.
3. Classify each test as `keep`, `merge`, `rewrite`, or `drop` against
   the three bars above. Only flag passing tests for removal.

## When rewriting tests

Apply these rules during execution when rewriting or adding kept tests:

- **Derive assertions from the spec.** State intended behavior in the
  test name first and assert literal expected values, passing inputs
  explicitly when defaults would decide the outcome.
- **Drive through the public entry point.** Use real collaborators
  (storage, temp files) and stub only external boundaries (prompts,
  display, clock, randomness, network).
- **Make guards falsifiable.** Pair skip tests with a positive control,
  and place valid items before invalid ones in atomicity tests.
- **Assert only pinned contract fields.** Compare field sets and values
  when order is free, and inject timestamps for time-dependent tests.
- **Keep fixtures minimal.** Use one helper per concept with realistic
  defaults, and table-driven cases for grammars or validators.

## Leave alone

- Passing tests that guard real data loss, public contracts, or silent
  regressions, even if they look small.
- Integration tests against real storage or sibling contracts.
