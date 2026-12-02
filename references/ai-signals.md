# Does the code read as AI-written?

When the user asks whether code feels human-written and says comments are
not the point, judge the design and style of the current code. Don't read
git history unless asked. Give a verdict with `file:line` for each signal,
and keep "justified here" apart from "a signal".

## Signals of AI-written code

1. **Every layer defends itself.** One value trimmed in the setter, the
   SQL helper and twice on the way out. Guards for states the writer
   cannot produce. Unreachable branches.
2. **Errors that cannot surface.** Catch-all handlers, a mock or default
   value returned on failure, an error logged as a warning and dropped.
3. **Failure handling everywhere at once.** Rollbacks, compensating
   records, isolated hook errors and leases in a small personal tool, as
   if each answered a reviewer's "what if". A person handles the failures that
   bit them.
4. **Frameworks before a second user.** A lease API with roles and
   disposer closures that one caller uses. (Check first: if many
   extensions use the hooks, the API is earned.)
5. **Ladders of tiny private functions**, forwarding to each other, one
   per field, each used once.
6. **Uneven technique.** A dense loop-macro trick next to a variable
   bound only to be returned.
7. **Rigor in one place, sloppiness in another.** Careful rollback logic,
   but an option declared in the wrong module.
8. **Constants and tables for fixed strings**, such as a named constant
   for a format's record type.
9. **Tooling and docs out of proportion.** A six-step CI and a long
   extension guide around version 0.1.0.
10. **Uniform, long docstrings** that explain design history in the same
   register.

## Signals of human-written code

Idiomatic use of the platform's own libraries, opinionated UX details from
daily use (a hint shown after a delay, `↵` for newlines in a table), a
small personal DSL, plain global state where the platform allows it.
