# Prose

Rewrite AI phrasing and enforce clean scope boundaries across comments,
symbol docs, Markdown docs, commit messages, and your own reports. Check
the language guide for comment-syntax exceptions.

## Phrasing patterns to rewrite

- **Em dashes, en dashes, and ` -- ` separators.** Split into two
  sentences, or use a comma or "so".
- **Middle-dot separators (`·`, `•`) in prose or headings.** Use commas,
  conjunctions, or separate sentences.
- **"A, not B", "rather than", and "instead of" contrasts.** State the
  positive fact and drop the strawman. Plain conditions such as
  `start is not a line boundary` are fine.
- **Colons joining two clauses, semicolons in prose, and `Label:`
  comment prefixes.** Write direct sentences without a prefix label.
- **`e.g.`, `i.e.`, and all-caps emphasis.** Use "for example" or
  "such as", and write emphasis in normal case.
- **Filler words and emojis.** Delete filler words ("quite",
  "genuinely", "deliberately", "straightforward", "robust",
  "comprehensive") and emojis in code or comments.
- **Noisy comments.** Delete comments that restate the next line or
  narrate past bugs and design history. Keep one or two lines of why.

## Symbol doc and Markdown boundaries

- **Scope each symbol doc to its own responsibility.** Document the
  contract (arguments, return value, errors) of the symbol itself,
  without reciting what callers, subscribers, other functions, or
  downstream extensions do with it.
- **Point to the canonical owner.** When another symbol, schema, or doc
  section owns a list of fields, keys, options, or steps, point to it
  and avoid duplicating the list or repeating option defaults in prose.
- **Name only what a package depends on.** A core doc does not catalogue
  extensions, a consumer doc does not list every producer, and a package
  does not name siblings.
- **Keep Markdown docs light for humans.** Write short, plain READMEs
  and keep design notes in separate docs or commit history. Reserve
  tables for structured lookups (such as API lists, keybindings, or
  schemas), and use short paragraphs or bullets for explanations and
  short lists.

## How to scan

1. Run two regex scans over prose, comments, and docs, skipping the
   items listed under `Leave alone`:
   - Case-insensitive phrasing and filler scan:

     ```
     —| -- | – |[·•]|, not |rather than|instead of|e\.g\.|i\.e\.|\b(quite|genuinely|deliberately|straightforward|robust|comprehensive)\b
     ```

   - Case-sensitive prose punctuation and all-caps scan:

     ```
     [a-z`'")]; [a-z`"]|[a-z`'")]: [a-zA-Z`(]|\b(NOT|NEVER|MUST|ALWAYS|ONLY|IS)\b
     ```

2. Inspect symbol docs and comment blocks of five lines or more to catch
   verbosity and comments restating adjacent code.
3. Audit symbol docs and Markdown docs for cross-module policy claims,
   duplicated field or step lists, and dense tables that read cleaner as
   prose or bullets.

## Leave alone

- Colons introducing a block list.
- Conventional file headers, section dividers, license text, and tags
  such as `TODO:`.
- Code literals, language or query keywords (such as uppercase boolean
  or schema keywords), and user-visible data strings (placeholders such
  as `"—"`, UI separators such as `" · "`, tooltips, and fixed output
  formats).
- Code behavior. If a prose mismatch reveals a code bug, report it
  separately.
