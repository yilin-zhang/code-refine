# Refactoring Emacs Lisp

Notes that apply only to Emacs Lisp.

## Tools

- **Find thin internal defuns.** Run
  `emacs --batch -Q -l languages/elisp/elisp-thin-defuns.el -f elisp-thin-defuns pkg/*.el pkg/tests/*.el`
  to list `--` defuns used at most twice or wrapping one plain call.
- **Check parens, byte-compile, and checkdoc.** Run `check-parens`,
  byte-compile with warnings as errors (treating "not known to be
  defined" as a failure), and run `checkdoc` to catch column-0 open
  parens inside docstrings.
- **Verify unfamiliar symbols and argument order.** Check symbols with
  `fboundp`, `boundp`, or `describe-function` against the target Emacs
  version. Check argument order on built-ins such as `puthash` and
  `seq-position` (which calls `TESTFN` as `(funcall testfn elt target)`).
- **Run throwaway scripts in batch.** Use `emacs --batch -Q` or the
  project's check scripts so analysis never touches a live Emacs session.

## Error and guard patterns

Search for `error`, `user-error`, `signal`, `condition-case`,
`ignore-errors`, `stringp`, `integerp`, `functionp`, `listp`,
`derived-mode-p`, `buffer-live-p`, `boundp`, and `copy-sequence`.

- Drop `integerp` before `format "%d"`, `listp` before iterating, and
  `derived-mode-p` inside commands bound only to that mode's keymap.
- Drop partial guards such as `(and x (fetch x))` when the next line
  fails on nil anyway.
- Simplify `(and x (stringp x) x)` on a string-or-nil value to `x`, and
  drop `(or s "")` around a string that is never nil.
- Drop `(when lst ...)` around `(delete x lst)` because `delete`
  handles nil directly.
- Drop `(when (file-exists-p f) ...)` around `(delete-file f)` when
  `TRASH` is nil, because `delete-file` already ignores missing files.
- Collapse `(file-missing nil) (file-error nil)` to `(file-error nil)`
  because `file-missing` is a subtype.
- Use `(with-current-buffer buf (bound-and-true-p opt-mode))` when
  `opt-mode` may not be loaded, because `buffer-local-value` signals
  `void-variable`.
- Keep `(and proc (process-live-p proc))` because `(process-live-p nil)`
  checks the current buffer's process.
- Keep `copy-sequence` before destructive built-ins (`sort`, `delete`)
  when the caller owns the list.

## Idioms and structure

- Keep internal `pkg--` prefixes consistent within a module, and avoid
  repeating the prefix stem in the suffix (such as
  `pkg-foo--set-foo-option`).
- Replace `car`/`cadr`/`caddr` and `nth` chains with `pcase-let` or
  `cl-destructuring-bind`.
- Keep hook, advice, timer, and process-sentinel functions named so
  `remove-hook`, `advice-remove`, and `describe-variable` stay usable.
- Re-indent edited regions with Emacs after mechanical renames.
- Prefer `rx` for non-trivial regexps. Emacs regexps have no PCRE
  escapes such as `\d` or lookaheads, and whitespace is `\s-`.
- Replace two-branch `(cond (X ...) (t ...))` with `(if X ... ...)`,
  and simplify `(not (null x))` in predicates to `(and x t)` or `x`.
- Replace `mapcar #'string-trim` followed by empty filtering with
  `(split-string s "\n" t "[ \t\r]+")`.
- Inline one-off format `defconst`s, and merge twin wrappers around the
  same call with `&optional`.
- Put defaults on `defcustom` definitions so call sites read them
  directly.
- Collapse `defface` specs that split `graphic` `:height` from `tty`
  `:height 1.0` into one `((t ...))` spec because terminals ignore
  `:height`.
- Pass `:array-type 'list` to `json-parse-string` to avoid
  `(append ... nil)`.
- Use `(assq key alist)` to distinguish a missing JSON key (nil) from
  JSON `null` (`:json-null`).
- Audit `require` forms (`cl-lib`, `seq`, `subr-x`, `map`) after
  inlining helpers and drop unused ones.

## Outdated APIs

- Drop `(require 'json)` when using `json-parse-string` or
  `json-serialize`, which are C primitives in Emacs 30+ (and 27+ with
  libjansson).
- Replace obsolete `if-let` and `when-let` (Emacs 31) with `if-let*`,
  `when-let*`, or `and-let*`.

## Prose

Leave `;;; Commentary:` headers, `help-echo` strings, and modeline
separators alone during prose cleanup.

## Tests

- Follow the project's test file layout and make sure each ERT file
  ends with `(provide '<name>)` when required by a runner.
- Use `cl-letf` with `(symbol-function ...)` to stub a global seam.
  `cl-flet` binds only lexically. Keep stubbed boundary seams named.
- In `cl-defun` fixtures, use `&key (field nil field-p)` so explicit nil
  is distinct from omitted arguments.
- Capture both stdout and stderr in ERT mutation scripts (ERT writes
  results to stderr), and keep parens balanced after each mutation.
