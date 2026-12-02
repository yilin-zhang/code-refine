# Tests

A suite is code the user maintains forever. The goal is tests that fail
when something real breaks. AI-grown suites drift toward many small tests
of internal steps, assertions that copy the implementation, and stubs
until only list handling is left.

A model that writes tests while reading the code tends to make the bug
the expected value (Zhao, Zhou and Cohen, ISSTA 2026, arXiv 2607.22883).
State the intended behavior first and write the test from that.

Never make a test pass by editing its assertion, skipping or deleting
it, or special-casing its inputs in the code. If the spec says the test
is wrong, say so and change it as a separate, reported step.

## When a test stays

Ask "why should this test stay?" A test stays only if it

1. **Protects data.** Breaking it would lose or corrupt data silently:
   rollback, log and database consistency, import validation, restore
   refusals, unsaved edits on kill, pruning, path validation.
2. **Pins a public contract.** Someone depends on the shape: file
   formats, hooks extensions subscribe to, public API results, on-disk
   naming, migrations, error types callers catch.
3. **Catches silent breakage.** Non-obvious behavior a user would not
   notice going wrong: DST and day boundaries, limit accounting, rule
   precedence, undo, two views of one state staying consistent.

A module with no tests is fine when nothing in it meets these bars.

## Tests that don't stay

- **An internal step a behavior test already covers**: normalizers, id
  counters, list and navigation helpers, overlay counts.
- **Restating the implementation**: parsing a style spec, checking a key
  binding, asserting a mode set a variable, counting stubbed timer calls.
- **Self-confirming checks**: the expected value comes from the code
  under test, fixtures built from its own constants, export→import round
  trips (symmetric bugs pass).
- **Stubbed into list handling**: lookup, existence check and write all
  stubbed.
- **Visible UI details that lose no data**: read-only state, cursor
  position, a highlight, syntax colouring. The user sees these the first time.
- **Conventions**: naming, list order, "every X has a doc". Use a comment.
- **Trivial guards**: a check of a one-line early return.

## Writing a test

1. **State the behavior first**, in the docstring, in terms of what the
   caller observes. The name says the same.
2. **Expected values are literals from the spec**: the README, the format,
   the domain rule. Say where a non-obvious literal comes from. If the
   output surprises you, check the spec before
   changing the expectation. When a default you didn't choose would decide
   the result, pass the input explicitly.
3. **One behavior per test, whole.** Drive it through the public entry
   point with real collaborators (database, buffer, file).
4. **Stub only the boundary**: prompts, display, the clock, randomness,
   the network.
5. **Make guards falsifiable.**
   - A "skips when unchanged" test needs a positive control, and the two
     runs must be distinguishable (distinct timestamps).
   - An atomicity test puts a valid item before the bad one.
   - Don't reset caches by hand unless simulating a restart.
6. **Tables for grammars and validators**: one test, an accepted and a
   rejected list, one example per rule class.
7. **Compare what the contract fixes**, such as field sets and values.
   Field order is usually free.
8. **Fixtures**: one helper per concept. Defaults are states the real
   code can produce. Build data through the public API when it can.
9. **Timing**: injected or distinct timestamps, or ranges. Never an exact
   elapsed time.

## Refining a suite

Work on a branch and don't change implementation code. Record bugs you
find and report them separately.

1. **Baseline**: count, lines per file, run time.
2. **Read every test file and helper.** Note behaviors tested at several
   layers.
3. **Plan as a table per file** (keep, merge, rewrite, drop, with a
   reason from above) in the plan, and wait for go. Halving an AI-grown
   suite is normal.
4. **Execute file by file**, running the suite after each. Merge split
   behaviors, rewrite stub-heavy tests against real collaborators,
   replace round trips with one-way literal tests, drop the rest.
   Drop only tests that pass.
5. **Delete unused helpers**; inline ones used once.
6. **Mutation check** every kept guard. A guard that
   survives its mutation is hollow. Fix the test.
7. **Report** count, lines and time before and after, per file, with
   deviations, hollow tests found and fixture problems left alone.

When a new test fails, check the fixture and the expectation against the
spec. If the spec backs the test, fix the code. If it backs the code,
report the test as wrong and fix it as a separate step.

## Reviewing a test change

- Does each new test protect data, pin a contract or catch silent
  breakage?
- Is any expected value computed by the code under test?
- Would it fail if the guarded behavior were removed?
- Is the behavior already tested at another layer?
