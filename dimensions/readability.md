# Readability

Make every symbol, parameter, local binding, and data access tell the
reader what it holds and does without chasing context. Check the
language guide for namespace, prefix, and destructuring conventions.

## What to look for

- **Shape-hiding names.** Parallel names with matching suffixes that
  hide different types or units (such as one holding items and another
  holding counts), and names that blur an item, its id, a count, or a
  collection.
- **Bare or generic names.** Adjectives or participles omitting the noun
  (such as `active` or `selected` without saying what they hold), and
  generic placeholders (`data`, `info`, `res`, `tmp`, `val2`).
- **Misleading verbs and blurry synonyms.** Function or predicate names
  whose verb disagrees with what the code does (such as a deletion
  helper named `sync`, or a removal predicate named `keep`), and
  near-synonym helpers in one module whose names obscure their boundary.
- **Cross-module term drift.** Two names for the same domain concept
  across sibling files, or inconsistent naming conventions inside a
  module.
- **Positional indexing where names belong.** Chained list or tuple
  accessors and raw numeric subscripts that hide what each slot means.
  Use named destructuring locally (and see `dimensions/architecture.md`
  for cross-module named types).

## How to scan

1. List exported and internal symbol names per file to spot vague names,
   near-synonyms, and competing terms for one concept.
2. Read parameters and local bindings inside core functions. Check
   whether each name reveals its value shape (item, id, count, list, or
   map) and matches its action.
3. Search for positional accessors and raw subscripts where named
   destructuring makes each slot explicit.

## Leave alone

- Public API names unless the user asked for a breaking rename and
  sibling repos have been checked.
- Short, idiomatic names in short loops or closures (`i`, `k`, `v`) or
  ubiquitous shared helpers.
- Cosmetic formatting churn unrelated to clarity.
