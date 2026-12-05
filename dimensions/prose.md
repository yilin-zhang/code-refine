# Prose

AI-written prose shows in its sentence shapes: em dashes, contrast
templates, label colons, filler words and comments that narrate design
history. Rewrite the shape and keep the meaning. This applies to
comments, docstrings, commit messages, docs and your own reports.

## Patterns to rewrite

1. **Em dashes, and ` -- ` used as one.** Split into two sentences, or
   use a comma or "so".
   - `skips its normal path — the buffer is backed by the DB` ->
     `skips its normal path.`
2. **"A, not B" contrasts**, along with `rather than` and `instead of`.
   State the positive fact and drop the strawman.
   - `informational rather than meaningful` -> `shown for reference`

   A plain condition is fine (`START is not a line boundary`).
3. **A colon joining two clauses.** Use two sentences, or "because"/
   "so".
   - `Safe to re-run: the install is idempotent` ->
     `Re-running is safe, because the install is idempotent.`
4. **"Label:" comments** such as `;; Best-effort: ...`. Write the
   sentence directly (`;; Drop any mark overlays already on this line.`).
5. **`e.g.` and `i.e.`** Use "for example", "such as", "say", or
   rewrite.
6. **All-caps emphasis** (`IS`, `NOT`, `MUST`, `NEVER`). Use normal
   case.
7. **Comments narrating reasoning or a past bug.** That belongs in the
   commit message. Keep one or two lines of why.
8. **Inflated docstrings.** Keep the contract (arguments, return value,
   who calls what) and trim to a few lines. When one explanation
   repeats across docstrings, state it once in the file header or on
   the option it belongs to.
9. **Filler words**: `quite`, `genuinely`, `deliberately`,
   `straightforward`, `robust`, `comprehensive`. Delete them.
10. **Comments that restate the next line**, numbered step comments
    (`# Step 1: load the config`) and emojis in code or comments.
    Delete them. Keep comments that explain why.

## Docs follow the dependency direction

- **A package's docs name only what it depends on.** A consumer README
  does not list every producer, a core README does not catalogue
  extensions, and a package does not name a sibling. Describe the
  contract, and put ordering facts in the package that causes them.
- **Name what a variable represents before using it in a path.** Write
  "the `images` folder inside your data directory (`pkg-directory`)" or
  define a placeholder once at the top. Do not repeat an option's
  default value in prose when the option defines it.
- **Keep the README short and plain.** It is a user guide, with design
  notes left out.

## Scan entry points

1. Run this regex scan over code comments, docstrings and docs, then
   read each hit in context:

   ```
   —| -- |, not |rather than|instead of|[a-z`'")]: [a-zA-Z`(]|(;;|//|#) [A-Z][a-z-]+( [a-z-]+)?: |e\.g\.|i\.e\.|\b(NOT|NEVER|MUST|IS)\b
   ```

   Skip package headers, code literals and SQL `NOT NULL`.
2. List docstrings and comment blocks of five lines or more, because
   grep misses verbosity and comments that restate the next line.
3. Check that each rewritten comment still matches the code next to it,
   and refill edited lines to the file's column limit.
4. Rescan the diff and the commit message before finishing.

## Leave alone

- Colons introducing a list (`Each event plist has keys:`).
- Conventional headers and tags (`;;; Commentary:`, `TODO:`, license
  text, package headers, section dividers).
- User-visible strings that are data (placeholders such as `"—"`,
  `help-echo` strings, fixed output formats).
- Code. If a prose mismatch reveals a code bug, report it separately.
