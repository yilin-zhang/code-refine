---
name: code-refine
description: >
  Use for refactoring, code cleanup, removing AI smell, improving naming
  and readability, trimming defensive code or unnecessary tests, and
  humanizing comments and docs.
---

# code-refine

Passing tests are the floor. The goal is code that reads as if a strong
human author wrote it: clean boundaries, no speculative guards, no dead
weight, plain naming, honest tests and plain prose.

## Dimensions

Load only the dimension files that match the task, plus
`languages/<lang>/README.md` when one exists for the codebase.

| Dimension | File | Focus |
|---|---|---|
| Architecture | `dimensions/architecture.md` | Module boundaries, state ownership, public APIs, extension points |
| Defensiveness | `dimensions/defensiveness.md` | Explicit errors, swallowed failures, redundant guards, dead branches |
| Simplicity | `dimensions/simplicity.md` | Thin wrappers, dead code, duplicate work, unnecessary machinery |
| Readability | `dimensions/readability.md` | Naming, prefix consistency, destructuring, idiomatic expression |
| Tests | `dimensions/tests.md` | Keeping tests that guard data, contracts or silent breakage; cutting the rest |
| Prose | `dimensions/prose.md` | Comments, docstrings, commit messages and docs |
| UI (optional) | `dimensions/ui.md` | Palette roles, keybinding consistency, visual checks for TUI/GUI |

## How to run

### Single-lens pass

When the user targets one concern (for example trimming defensive
errors, auditing tests or cleaning prose) or a small change, read the
matching dimension file(s) and `languages/<lang>/README.md`, run its
scan entry points, and work directly.

### Full refine (parallel subagents)

When doing a broad refactor, a codebase sweep or an "AI smell" audit,
split by dimension and dispatch read-only subagents in parallel so each
lens goes deep on one concern.

Give each subagent:

1. One dimension file from `dimensions/`.
2. `languages/<lang>/README.md` if present.
3. The target files or modules.
4. This required output shape:
   - Findings ranked `[High]`, `[Medium]` or `[Low]`, each with
     `file:line`, what is wrong, why it is not a real boundary, and the
     concrete change.
   - A short `Justified and kept` list naming boundary checks or
     structures the subagent inspected and chose to keep.

## Synthesize and execute

1. **Verify every subagent finding against the code.** Subagent
   mistakes sound as confident as real findings. Drop false positives
   before reporting.
2. **Resolve cross-dimension conflicts in priority order:**
   `Architecture -> Defensiveness / Simplicity -> Readability -> Tests / Prose`.
   Structure comes first, subtraction second, naming and wording last.
3. **Check external callers and real APIs.** Grep sibling repos
   (extensions, plugins, docs) before renaming or removing public
   symbols. Verify any API you introduce against the installed version.
4. **Present or execute.** For a full sweep, present the deduplicated
   findings grouped by dimension so the user can pick what to apply.
   On pushback, re-judge item by item and state what you keep (with
   evidence) and what you drop (with the reason).
5. **Verify after edits.** Run the formatter, linter (warnings as
   errors) and full test suite, plus tests of affected sibling repos.
   Mutation-check edited or kept guard tests. Report what changed, what
   was left alone and what was verified, following `dimensions/prose.md`.

## Optional tools

- `scripts/codeshot.py OUTDIR LABEL files...` renders files into
  compact multi-column PNGs when you want a visual overview of module
  shape.
- Language-specific scripts live under `languages/<lang>/` (for example
  `languages/elisp/elisp-thin-defuns.el`).
