# Design rules

Most design mistakes in agent-written code fall into four groups:

- **Design given up for convenience**, to save a few call-site edits.
- **Fake modules**: files split by size that still reach into each other.
- **Facts written twice**, so one copy was forgotten.
- **Code enforcing trivia**: types or tests whose only job is a rule a
  comment would carry.

## Structure

- **Split by responsibility, never by size.** One file is one concept,
  roughly 150–600 lines.
  - A new feature goes into the module whose concept it extends. Before
    adding a file, name the module it would belong to and why that module
    can't hold it. A fallback renderer for one kind of output belongs in
    the module that already renders it.
  - Merge files that are only glue.
- **Narrow interfaces.** What a module exposes matters more than how
  many things it exposes.
  - Public fields mean the parent maintains the child's invariants. Make
    them private and expose methods.
  - Sibling files reaching into each other's internals usually means one
    type was cut into files by size.
  - The test: if you replaced the module's insides, how much of the parent
    would change?
- **One owner per piece of state.** Others read through accessors and
  change it through the owner's methods.
- **A flow lives in one module.** A multi-step dialog has one entry point
  and one `answer` function.
- **Return what happened.** A worker returns a list of updates and the
  owner reacts. A component takes a small context holding only the parts
  it uses.
- **Layers point one way.** Each kind of thing has one home: SQL in one
  module, path layout in one module, no human-facing text in the core.
- **Delete what isn't needed**: dead code, unread fields, compatibility
  shims, duplicate helpers. Show line counts when volume is in question.
- **Inline thin private helpers.** A private function that only forwards,
  or is a line or two used once or twice, makes the reader jump for
  nothing. Public API may forward. Keep a private helper when it is
  - a named callback (hook, advice, timer, sentinel);
  - a layer boundary (SQL, a subprocess, a file format);
  - a seam tests stub (a prompt, the clock, the network);
  - a real step of about ten lines or more;
  - an accessor used in several places whose name says what the data
    means.

  Two names for one function become one.
- **Reuse before you write.** Before adding a helper, grep the repo and
  check the standard library for one that already does the job. A second
  implementation of an existing helper is a defect.
- **Follow the file's conventions.** Use the names, idioms and error
  style already there. A new name for a concept that already has one
  reads as a second author.
- **Utilities live with their only user.** A shared section holds only
  what several modules use.
- **Validate at the boundary, then trust the data.** Normalize once where
  input enters. Delete re-checks at every layer, guards for states the
  writer cannot produce, unreachable branches and arguments nobody
  passes. Before deleting a path for old data, check whether old data
  exists and whether the code still reads it.
- **Let errors surface.** Delete catch-all handlers, errors downgraded
  to warnings, and fallback or default values that hide a failure. Catch
  an error only where you can handle it, and say what you do with it.
- **Fix the cause.** A cast to silence the type checker, a lint
  suppression, a sleep around a race or a retry around a bug hides the
  problem. Fix it or report it.
- **Mechanisms must earn their weight.** Rollbacks, caches, error
  isolation and leases stay when they protect data or speed. A framework
  built for one caller is replaced by the simplest thing that works.
- **Question rarely used features with heavy code.** If the user or an
  agent can do the job directly, propose deleting it. Say what is lost
  and let the user decide.
- **Plain control flow.** A multi-way branch with one test and a fallback
  is an `if`. Prefer the library's own option to a hand-written regexp or
  conversion. Clever code next to plain code reads as two authors.
- **Defaults belong in the option.** Put the default in the option or
  config field itself, as a relative path resolved against the base
  directory. Don't fall back to a literal inside a function, and delete
  options that only repeat a core setting.
- **A package owns its own files.** A player doesn't know a generator's
  cache directory. The generator registers how to find its files.

## Design over convenience, conventions as comments

These pull in opposite directions. Know which applies.

**Never give up a sound design to save local effort.**

| Rejected reason | Right design |
|---|---|
| "An enum would need a conversion at a hundred call sites" | A closed set of roles is an enum, with a method such as `style()` so call sites stay short. |
| "It compiles and the tests pass" | Not done if the structure is wrong. |
| "I'll fix this one place I forgot" | The fact lives in several places. Fix that. |

**Don't enforce minor conventions in code.** A display order, a naming
rule or a grouping is a convention. Write the list in order with a
comment stating the rule. Rejected examples: an enum plus sort logic to
group legend keys, a test parsing `--help` for doc comments, a test that
error codes are SCREAMING_SNAKE. An enum the code reasons about is design.
A check that only keeps a list tidy is ceremony.

**One source for every fact.** A key is listed once, where it acts: a
panel's keys in that panel, global keys in the key bar.

**Don't over-apply it.** Merge copies only when they can drift or when one
bypasses an existing helper. Rejected: a lookup table for names a spec
fixes forever, a SELECT list generated from a column table, constants for
a file format's fixed strings. A jump costs the reader. A real drift is
the reason to pay it, such as two queries encoding the same rule that
had already disagreed, so a counter and a list showed different items.
