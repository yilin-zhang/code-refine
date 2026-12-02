# Working agreement

How a task runs with this user, from plan to commit.

## Plan

1. **Write the plan in `PLAN.md`.** Overwrite it with each new plan.
   Never `git add` it, and don't add it to `.gitignore`.
2. **Analyse each problem**: what is wrong, why, and what it costs.
   Describe the target structure and the steps. Say what you won't
   change, and why.
3. **Go one category at a time when asked.** If the user wants to walk
   the plan step by step, present one category, wait, then the next.
4. **Keep the plan honest.** After each round, append a status section:
   what changed, what deviated and what was left on purpose.

## Execute

1. **Work on a branch.**
2. **Don't stop once the user says go.** Do every step, including
   problems found on the way.
3. **Take in requests that arrive mid-task.** Finish the current change
   cleanly, then fold them in.
4. **Learn from a rejected rule.** When the user rejects a rule you
   over-applied, write down the criterion and use it for the rest of the
   work.

## Commits

1. **Commit only when asked**, as a few topic commits. Never push unless
   asked. No AI attribution.
2. **Say so if a commit alone doesn't build.**
3. **List changes outside the repo.** Edits to a sibling repo or a skill
   file are not on the branch. Name them in the report.
