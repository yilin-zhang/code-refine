---
name: code-refine
description: >
  Use for refactoring, code cleanup, removing AI smell, improving naming
  and readability, trimming defensive code or unnecessary tests, and
  humanizing comments and docs.
---

# code-refine

Passing tests are the floor. Clean up leaky boundaries, speculative
guards, bloated payloads, dead code, obscure names, hollow tests, and
wordy prose.

## Dimensions

Each file in `dimensions/` is a language-agnostic lens focused on one
concern. Pair it with `languages/<lang>/README.md` when one exists for
the codebase. Language syntax, grep terms, idioms, outdated APIs, and
helper scripts live in the language guide.

- `dimensions/architecture.md` covers module boundaries, dependency
  direction, state ownership, and public API surface.
- `dimensions/defensiveness.md` covers boundary validation, internal
  invariants, swallowed errors, and phantom compatibility.
- `dimensions/simplicity.md` covers bloated return payloads, thin
  wrappers, dead internal code, duplicate logic, and cheap-work caches.
- `dimensions/readability.md` covers clear naming, value-shape clues,
  cross-module term consistency, and named destructuring.
- `dimensions/tests.md` covers keeping tests that guard data,
  contracts, or silent breakage and cutting the rest.
- `dimensions/prose.md` covers comments, symbol docs, commit messages,
  and Markdown docs.
- `dimensions/ui.md` covers optional visual roles, keybindings, and
  layout checks for TUI and GUI code.

## How to run

### Single-lens pass

When the user targets one concern or a small change, load the matching
dimension file and `languages/<lang>/README.md`, follow its scan steps,
and work directly.

### Full refine (parallel subagents)

For a broad cleanup, split by dimension and dispatch read-only
subagents in parallel so each lens stays focused on one concern.
`dimensions/tests.md` owns test files and fixture helpers, while the
other lenses target production code unless asked otherwise.

Give each subagent:

1. One dimension file from `dimensions/`.
2. `languages/<lang>/README.md` if present.
3. The target files or modules.
4. This required output shape:
   - Findings ranked `[High]`, `[Medium]`, or `[Low]`, each with
     `file:line`, what is wrong, why it violates this lens, and the
     concrete change.
   - A short `Justified and kept` list naming items or patterns the
     subagent inspected and chose to keep.

## Synthesize and execute

1. **Verify every subagent finding against the code.** Subagent
   mistakes sound as confident as real findings. Drop false positives
   before reporting.
2. **Resolve cross-dimension conflicts in priority order.** Apply
   Architecture first, Defensiveness and Simplicity second, Readability
   and UI third, and Tests and Prose last.
3. **Check external callers and real APIs.** Search sibling repos
   before renaming or removing public symbols, and verify any new API
   against the installed version.
4. **Present or execute.** For a full sweep, present the deduplicated
   findings grouped by dimension so the user can choose what to apply.
   On pushback, re-judge item by item and state what you keep and what
   you drop.
5. **Verify after edits.** Run the formatter, linter (warnings as
   errors), full test suite, and affected sibling repo tests.
   Mutation-check edited or kept guard tests by breaking the guarded
   code temporarily and confirming the suite fails. Check that rewritten
   comments match adjacent code, refill edited lines to the file's
   column limit, and rescan the diff and commit message with
   `dimensions/prose.md`.

## Optional tools

- `scripts/codeshot.py OUTDIR LABEL files...` renders files into
  compact multi-column PNGs using macOS Quick Look (`qlmanage`) for a
  visual overview of module shape. Highlight rules live in
  `languages/<lang>/codeshot_rules.py`.
- Language-specific scripts live under `languages/<lang>/` and are
  documented in that language's `README.md`.
