# Readability

Read the code line by line as an experienced author of the language.
Improve naming, destructuring, local clarity and idiomatic expression.

## What to look for

- **Unclear or inconsistent naming.**
  - Vague names (`data`, `info`, `res`, `tmp`, `val2`) where a domain
    word makes the line self-explanatory.
  - Two different names for the same concept across modules, which
    reads like two authors.
  - Internal prefix mismatches within a module, or prefixes repeated in
    the symbol's suffix (such as `pkg-foo--set-foo-option`).
- **Positional indexing where names belong.** Chains like `car`/`cadr`/
  `caddr`, `nth 2`, or raw tuple indices (`row[3]`) hide what each slot
  means. Use named destructuring or record accessors.
- **Uneven technique within one file.** A clever macro or terse
  one-liner sitting next to a variable bound only to be returned on the
  next line reads as stitched-together model output. Keep the register
  steady and plain.
- **Unidiomatic code.** Patterns imported from another language or from
  outdated versions of the current language. Check
  `languages/<lang>/README.md` for idiomatic replacements and outdated
  APIs.
- **Tangled local flow.** Deep nesting that flattens cleanly with early
  returns, or expressions split across noisy temporary bindings that
  obscure the data flow.

## Scan entry points

1. List all exported and internal symbol names per file to spot prefix
   drift, duplicated stems and competing terms for one concept.
2. Grep positional accessors (`cadr`, `caddr`, `nth`, raw tuple
   subscripts) and inspect whether destructuring makes them clearer.
3. Check the patterns table and outdated-knowledge table in
   `languages/<lang>/README.md`.
4. Read hot functions top to bottom for abrupt shifts in style or
   unnecessary nesting.

## Leave alone

- Public API names unless the user asked for a breaking rename and
  sibling repos have been checked.
- Short, idiomatic names for ubiquitous helpers (such as a shared clock
  helper) or tiny local lambdas (`k`, `v`, `i`).
- Purely cosmetic formatting churn unrelated to clarity.
