# Method

How to look at code before changing it, how to verify the change and how
to report it.

## Look before you change

grep and file summaries miss the shape of the code. Do this before the
change and again after it.

1. **Render code as images.** `scripts/codeshot.py OUTDIR LABEL files…`
   lays files out in small-font columns, about 900 lines per image. Read
   for shape: big string tables, parallel `match` ladders, dense
   error-handling streaks, tests that dwarf the code, files that are
   mostly glue. After the change, render again to catch stale comments,
   leftover lines and lopsided modules.
2. **Measure.** Count what each module exposes, writes into another
   module's state, outside field reads and file sizes. Report before and
   after.
3. **Find candidates with a script.** A list picked by reading is always
   incomplete. List every private function with its use count, test-use
   count, length and whether its body is one call. Judge every row, then
   check the screenshots for what the list cannot show. Rerun after the
   change and account for every remaining row. If the output looks too
   clean, check the script.
4. **Read the whole layer** around the hot file. Note who calls what.
5. **Look outside the repo** before renaming or deleting. Grep sibling
   repos (extensions, plugins, skills, docs) for every name you touch,
   run their tests and fix their docs.
6. **Check every API you introduce** against the installed version: its
   source, its help or its docs. Functions, options and packages
   remembered from training may be outdated or invented.
7. **Verify what subagents report.** Give them the principles and the
   script output, ask for `file:line` findings with a verdict each, and
   check every finding against the code. Their mistakes sound as sure as
   their correct findings.

## Pushback

A pushback asks for a second look. Re-judge each item and return two
lists: what you still recommend, with evidence, and what you drop, with
the reason. Retracting nearly everything is as wrong as defending
everything.

## Verification checklist

Run before every report.

1. Formatter, linter with warnings as errors, full test suite. Report the
   real numbers.
2. Screenshots of every screen and state the change touches. Check
   behaviour as well as looks.
3. Code screenshots of the changed modules.
4. Before and after measurements of what the refactor was about.
5. Real data when available, such as a dry run on the user's library.
6. Code no test covers, run once by hand. The report says so.
7. A mutation check: break each guard, run the suite, restore. A
   mutation nothing catches is a hollow test or a no-op mutation. Tell
   which. Restore from a backup copy; never `git checkout` a file with
   uncommitted work.
8. The tests of sibling repos that use the changed code.
9. The candidate scan again, every remaining row accounted for.
10. The whole diff, read once more. Revert edits the plan did not name,
    such as reformatting, renames and drive-by fixes, or list them as
    separate proposals.

## Reporting

- List what you left alone and why, and record it in the plan.
- If the user caught a design mistake, say so and fix the structure, not
  just the instance.
- Don't call something done that you haven't looked at.
