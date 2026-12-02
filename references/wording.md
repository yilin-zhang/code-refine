# Wording

AI-written prose shows in its sentence shapes: an em dash, a "this, not
that" contrast, a colon hanging an explanation off a label.
Rewrite the shape and keep the meaning. This applies to comments,
docstrings, commit messages, docs and your own replies.

## Patterns to rewrite

1. **Em dashes, and ` -- ` used as one.** Split into two sentences, or
   use a comma or "so".
   - `skips its normal path — the buffer is backed by the DB` →
     `skips its normal path.`
2. **"A, not B" contrasts**, also `rather than`, `instead of`. State the
   positive fact and drop the strawman.
   - `informational rather than meaningful` → `shown for reference`

   A plain condition is fine: `START is not a line boundary`.
3. **A colon joining two clauses.** Use two sentences, or because/so.
   - `Safe to re-run: the install is idempotent` →
     `Re-running is safe, because the install is idempotent.`
4. **"Label:" comments** such as `;; Best-effort: ...`. Write the
   sentence: `;; Drop any mark overlays already on this line.`
5. **`e.g.` and `i.e.`** Use "for example", "such as", "say", or rewrite.
6. **All-caps emphasis** (`IS`, `NOT`, `MUST`, `NEVER`). Use normal case.
7. **Comments that narrate reasoning or a past bug.** That belongs in the
   commit message. Keep one or two lines of why.
8. **Inflated docstrings.** Keep the contract (arguments, return value,
   who calls what) and cut to a few lines. When one explanation repeats
   across several docstrings, keep it once, in the file header or the
   option it belongs to.
9. **Filler**: quite, genuinely, deliberately, straightforward, robust,
   comprehensive. Delete.
10. **Comments that restate the next line**, numbered step comments
    (`# Step 1: load the config`) and emojis in code or comments. Delete
    them. Keep comments that say why. The scan below misses these, so
    read the comments.

## Docs follow the dependency direction

- **A package's docs name only what it depends on.** A player's README
  doesn't list the generators that feed it, a core README doesn't
  catalogue its extensions, and a package doesn't name a sibling ("runs
  before the X one"). Describe the contract instead ("generators
  register a resolver; hook depth sets the order"), and put an ordering
  fact in the package that causes it. The same goes for tests: a package
  tests its contract with a stand-in, not by loading a sibling.
- **Say what a variable is before using it as a path.**
  `pkg-directory/images/` reads like a folder literally named
  `pkg-directory`. Write "the `images` folder inside your data directory
  (`pkg-directory`)", or define a placeholder such as `<data-dir>` once
  at the top. Don't repeat the variable's default value; it lives in one
  place, the option itself.
- **The README is not a design document.** Keep it short and plain.

## Leave alone

- Colons that introduce a list (`Each event plist has keys:`).
- Conventional tags and headers (`;;; Commentary:`, `TODO:`, license
  text, package headers, section separators such as `;; -- name ---`).
- User-visible strings that are data: a `"—"` placeholder, a
  `help-echo` format, an output format a generator must follow.
- Code. If a rewrite seems to need a code change, stop and report it.

## Workflow

1. **Scan**, then read each hit in context:

   ```
   —| -- |, not |rather than|instead of|[a-z`'")]: [a-zA-Z`(]|(;;|//|#) [A-Z][a-z-]+( [a-z-]+)?: |e\.g\.|i\.e\.|\b(NOT|NEVER|MUST|IS)\b
   ```

   Skip package headers, code and SQL `NOT NULL`. Also look for lines
   ending in `:` that continue the sentence, and list docstrings and
   comment blocks of five lines or more. Grep misses verbosity.
2. **Rewrite** one hit at a time. Check the new sentence is still true
   for the code next to it. If comment and code disagree, fix the comment
   and report the mismatch.
3. **Don't "fix" what isn't broken.** Read the callee before calling
   something a bug.
4. **Refill** to the file's fill column. No changed line gets longer than
   the file's limit.
5. **Rescan the diff.** Your replacements and your commit message must
   pass the same scan.
6. **Report** a few before/after examples, what you left alone and why,
   and what you could not verify.
