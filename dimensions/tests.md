# Tests

A test suite is code the user maintains forever. Tests should fail when
something real breaks. AI-grown suites drift toward many small checks
of internal steps, assertions that copy the implementation, and stubs
until only list handling remains.

A model writing tests while reading code tends to turn the bug into the
expected value (Zhao, Zhou and Cohen, ISSTA 2026, arXiv 2607.22883).
State the intended behavior first and write the test from that.

Never make a test pass by weakening its assertion, skipping or deleting
it, or special-casing its input in production code. If the spec says
the test is wrong, report that and change it as a separate step.

## When a test stays

A test stays only if it does at least one of these:

1. **Protects data.** Breaking it would lose or corrupt data silently
   (rollbacks, log and database consistency, import validation, restore
   refusals, unsaved edits on close, pruning, path validation).
2. **Pins a public contract.** Callers depend on the shape (file
   formats, hooks extensions subscribe to, public API outputs, on-disk
   naming, migrations, error types callers catch).
3. **Catches silent breakage.** Non-obvious behavior a user would not
   spot right away (DST and day boundaries, limit accounting, rule
   precedence, undo, two views of one state staying in sync).

A module with no tests is fine when nothing in it meets these bars.

## What to cut or rewrite

- **Internal steps already covered by a behavior test**: normalizers,
  id counters, list helpers, overlay counts.
- **Restating the implementation**: parsing a style spec, checking a
  key binding, asserting a mode set a variable, counting stubbed timer
  calls.
- **Self-confirming checks**: expected values computed by the code
  under test, fixtures built from its own constants, or export-import
  round trips where symmetric bugs pass.
- **Stubbed into list handling**: lookup, existence check and write all
  stubbed out.
- **Visible UI details that lose no data**: read-only flags, cursor
  position, highlights, syntax coloring.
- **Conventions**: naming rules, list ordering, doc presence checks.
  Use a comment.
- **Trivial guards**: a dedicated test for a one-line early return.

## Writing or rewriting a test

1. **State the behavior first** in the test name and docstring, in
   terms of what the caller observes.
2. **Use literal expected values from the spec**, and note where a
   non-obvious literal comes from. Pass inputs explicitly when a
   default would decide the outcome.
3. **Test one behavior whole**, driven through the public entry point
   with real collaborators (database, buffer, temp files).
4. **Stub only the boundary**: prompts, display, clock, randomness,
   network.
5. **Make guards falsifiable.** A skip-when-unchanged test needs a
   positive control and distinguishable runs. An atomicity test puts a
   valid item before the bad one. Avoid manual cache resets unless
   simulating a restart.
6. **Use tables for grammars and validators**: one test with accepted
   and rejected cases, one example per rule class.
7. **Compare only what the contract fixes**, such as field sets and
   values when order is free.
8. **Keep fixtures minimal**: one helper per concept, with defaults
   matching states real code produces.
9. **Avoid exact elapsed timings**: use injected timestamps or ranges.

## Scan entry points

1. Measure baseline test count, lines per file and run time.
2. Read every test file and fixture helper. Note behaviors tested at
   multiple layers and unused helpers.
3. Classify each test as `keep`, `merge`, `rewrite` or `drop` against
   the three retention bars above. Drop only passing tests.
4. Mutation-check every kept guard test by breaking the guarded code
   temporarily and confirming the suite fails. A guard that survives
   its mutation is hollow.

## Leave alone

- Passing tests that guard real data loss, public contracts or silent
  regressions, even if they look small.
- Integration tests against real storage or sibling contracts.
