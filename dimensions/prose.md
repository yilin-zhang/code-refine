# Prose

AI-written prose shows in its sentence shapes: em dashes, middle-dot
separators, contrast templates, label colons, filler words, bloated
tables and comments that narrate design history. Rewrite the shape and
keep the meaning. This applies to comments, docstrings, commit
messages, docs and your own reports.

## Patterns to rewrite

1. **Em dashes, and ` -- ` used as one.** Split into two sentences, or
   use a comma or "so".
   - `skips its normal path — the buffer is backed by the DB` ->
     `skips its normal path.`
2. **Middle-dot separators (`·`, `•`) in prose or headings.** Use
   commas, conjunctions, or separate sentences.
   - `fast · lightweight · zero-config` ->
     `fast, lightweight, and zero-config`
3. **"A, not B" contrasts**, along with `rather than` and `instead of`.
   State the positive fact and drop the strawman.
   - `informational rather than meaningful` -> `shown for reference`

   A plain condition is fine (`START is not a line boundary`).
4. **A colon joining two clauses.** Use two sentences, or "because"/
   "so".
   - `Safe to re-run: the install is idempotent` ->
     `Re-running is safe, because the install is idempotent.`
5. **"Label:" comments** such as `;; Best-effort: ...`. Write the
   sentence directly (`;; Drop any mark overlays already on this line.`).
6. **`e.g.` and `i.e.`** Use "for example", "such as", "say", or
   rewrite.
7. **All-caps emphasis** (`IS`, `NOT`, `MUST`, `NEVER`). Use normal
   case.
8. **Comments narrating reasoning or a past bug.** That belongs in the
   commit message. Keep one or two lines of why.
9. **Inflated docstrings.** Keep the contract (arguments, return value,
   errors) and trim to a few lines. When one explanation repeats across
   docstrings, state it once in the file header or on the option it
   belongs to.
10. **Filler words**: `quite`, `genuinely`, `deliberately`,
    `straightforward`, `robust`, `comprehensive`. Delete them.
11. **Comments that restate the next line** and emojis in code or
    comments. Delete them. Keep comments that explain why.

## Scope and structure of docs and docstrings

- **Scope each docstring to its own responsibility.** Describe what the
  function or variable itself does, without reciting what callers,
  hooks, other functions or downstream extensions do with it. For
  example, a buffer-registration helper should not document disconnect
  or restore policy, and a parser should not describe its caller's
  transaction order.
- **Point to the canonical owner and avoid re-listing its schema or
  steps.** When another function, table or doc section owns a list of
  fields, columns, keys or script steps, point to it so updates stay in
  one place.
- **A package's docs name only what it depends on.** A consumer README
  does not list every producer, a core README does not catalogue
  extensions, and a package does not name a sibling. Describe the
  contract, and put ordering facts in the package that causes them.
- **Name what a variable represents before using it in a path.** Write
  "the `images` folder inside your data directory (`pkg-directory`)" or
  define a placeholder once at the top. Do not repeat an option's
  default value in prose when the option defines it.
- **Write Markdown docs for humans to scan comfortably.** Keep READMEs
  short and plain, with design notes left out. Reserve tables for
  genuine structured lookups (such as an API list, keybindings or
  schema), and use plain paragraphs or bullets for explanations,
  trade-offs and short lists so the doc stays light and uncluttered.

## Scan entry points

1. Run this regex scan over code comments, docstrings and docs, then
   read each hit in context:

   ```
   —| -- |[·•]|, not |rather than|instead of|[a-z`'")]: [a-zA-Z`(]|(;;|//|#) [A-Z][a-z-]+( [a-z-]+)?: |e\.g\.|i\.e\.|\b(NOT|NEVER|MUST|IS)\b
   ```

   Skip package headers, code literals and SQL `NOT NULL`.
2. List docstrings and comment blocks of five lines or more, because
   grep misses verbosity and comments that restate the next line.
3. Audit docstrings, comments and docs for cross-function or
   cross-module policy claims, caller enumerations, duplicated field or
   step lists, and Markdown tables that would read cleaner as prose or
   bullets.
4. Check that each rewritten comment still matches the code next to it,
   and refill edited lines to the file's column limit.
5. Rescan the diff and the commit message before finishing.

## Leave alone

- Colons introducing a list (`Each event plist has keys:`).
- Conventional headers and tags (`;;; Commentary:`, `TODO:`, license
  text, package headers, section dividers).
- User-visible strings that are data (placeholders such as `"—"`,
  modeline or UI separators such as `" · "`, `help-echo` strings,
  fixed output formats).
- Code. If a prose mismatch reveals a code bug, report it separately.
