---
name: code-refine
description: >
  Use for refactoring, design review, code cleanup, writing or trimming
  tests, humanizing comments and docs that sound AI-written, or judging
  whether code looks AI-written.
---

# code-refine

Passing tests are the floor. A senior reader checks the design, whether
the tests are honest and whether the wording is plain.

## Steps

1. **Load the references for the task.**

   | Task | Read |
   |---|---|
   | Any refactor or review | `references/method.md`, `references/design.md` |
   | Tests: write, trim, review | `references/tests.md` |
   | Comments, docstrings, commits, docs | `references/wording.md` |
   | "Does this look AI-written?" | `references/ai-signals.md` |
   | TUI or GUI code | `references/ui.md` |
   | Planning, pacing, branches, commits | `workflow.md` |

   Then check `languages/` for the code's language. If its directory
   has a `README.md`, read it. It says how the general rules look in
   that language and which extra tools it has.

2. **Plan before you change.** Write down the problems, the target, the
   steps and what you leave alone, and wait for the user's go.

3. **Look before you change.** Render the code with
   `scripts/codeshot.py`, list candidates with a script, read the whole
   layer and grep sibling repos for every name you touch.

4. **Execute without stopping** once the user says go.

5. **Hold your position on pushback.** Re-judge item by item. Report what
   you keep, with evidence, and what you drop, with the reason.

6. **Verify.** Lint, full test suite, a mutation check for every guard
   test, the candidate scan again, and the tests of sibling repos.

7. **Report** in plain sentences: what changed, the numbers before and
   after, what you checked and what you left alone. Your own text follows
   `references/wording.md`.
