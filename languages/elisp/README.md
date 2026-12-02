# Refactoring Emacs Lisp

Notes that only apply to Elisp.

## Tools

- **Find thin internal defuns.**

  ```
  emacs --batch -Q -l <skill>/languages/elisp/elisp-thin-defuns.el -f elisp-thin-defuns \
    pkg/*.el pkg/tests/*.el
  ```

  It prints every `--` defun used at most twice, or whose body is one
  plain call, with its source uses, test uses, length and body. Judge
  every row. Run it again after the change.
- **Code screenshots.** `<skill>/scripts/codeshot.py` highlights `.el`
  files. Public `defun`s are gold, `defvar`/`defcustom`/`defface` green,
  error handling red and `ert-deftest` sections dimmed.
- **Lint docstrings with checkdoc.** It catches an open paren in column 0
  inside a docstring, which a rewrite of the wording can introduce.
- **Run scans with `emacs --batch -Q`.** Throwaway analysis scripts do not
  belong in the user's live Emacs. One that turned on `emacs-lisp-mode` in
  temp buffers hung `emacsclient`. Use the project's own check scripts for
  compiling and testing; they already run in batch.
- **ERT prints its results to stderr.** A mutation-check script that reads
  only stdout reports "no failure" for every mutation. Capture both.
  Mutations must keep the parens balanced, or the file fails to load and
  the run proves nothing. Check a baseline run first: in zsh an unquoted
  `$args` is not split, so `-L dir` reaches Emacs as one argument.

## Check what the model wrote

Models invent plausible Elisp names, drop parens and borrow syntax from
other Lisps and regex dialects.

- **Every unfamiliar symbol exists.** Check it with `fboundp`, `boundp`
  or `describe-function` in the running Emacs. Treat the byte-compiler's
  "not known to be defined" warnings as errors. Third-party package APIs
  need the package source.
- **Parens balance.** Run `check-parens` and byte-compile after every
  edit.
- **Regexps use Emacs syntax.** PCRE escapes such as `\d` and
  lookaheads do not exist, and `\s` takes a syntax class (`\s-` for
  whitespace). Prefer `rx` for anything non-trivial.
- **Argument order** of built-ins such as `puthash` and `seq-position`.
  Check the signature.
- **`cl-letf` replaces a global function** in a test, through
  `(symbol-function ...)`. `cl-flet` binds a new local name and does not.

## What to keep named

- Hook, advice, timer and process-sentinel functions stay named, so
  `remove-hook` and `advice-remove` can find them and `describe-variable`
  shows something readable.
- Anything a test replaces with `cl-letf` (a prompt, the clock, a
  download) is a seam; keep it named.
- A defun that holds SQL stays in the db layer, even when one caller uses
  it.

## Tests

One `tests/<module>-test.el` per module, each ending in
`(provide '<module>-test)`. ERT is the runner.

## Patterns to remove

| Pattern | Replace with |
|---|---|
| `(cond (X ...) (t ...))` | `(if X ... ...)` |
| `(not (null x))` in a predicate | `(and x t)`, or return `x` |
| `(when lst (setq lst (delete x lst)))` | `(setq lst (delete x lst))` |
| `(and x (stringp x) x)` on a value that is a string or nil | `x` |
| `(defconst pkg-kind-foo "foo")` for a fixed format string | the literal |
| Two names for one function (`pkg--now` and `pkg--time->ts`, both wrapping the same call) | one name with `&optional` |
| `(string-trim (or s ""))` where `s` is never nil | the value as it is |
| `mapcar #'string-trim` then filter empties | `(split-string s "\n" t "[ \t\r]+")` |
| `(append (json-parse-string s) nil)` | `:array-type 'list` |
| A sentinel to tell a missing JSON key from `null` | `(assq key alist)`, which returns nil when the key is missing and `(key . :json-null)` when it is null |
| `(require 'json)` for `json-parse-string`/`json-serialize` | nothing; they are C primitives (Emacs 30+, or 27+ built with libjansson) |
| `if-let`, `when-let` (obsolete in Emacs 31) | `if-let*`, `when-let*`, `and-let*` |
| `(file-missing nil) (file-error nil)` | `(file-error nil)`; `file-missing` is a subtype |
| `(when (file-exists-p f) (delete-file f))` | `(delete-file f)`, which ignores a missing file (with TRASH non-nil it signals, so keep the check there) |
| `(expand-file-name (or pkg-dir "images") base-directory)` | `(defcustom pkg-dir "images" ...)` and `(expand-file-name pkg-dir base-directory)`; an absolute value still wins |
| A player that falls back to a generator's cache directory | the generator adds a resolver to the player's hook; order with `add-hook` depth (`90` runs late) |
| A `defface` with `((type graphic) ... :height 1.2)` and `((type tty) ... :height 1.0)` | one `((t ... :height 1.2))`; terminals ignore `:height` |

## Gotchas found while refactoring

- **Optional features and buffer-local values.** `(buffer-local-value
  'some-mode buf)` signals `void-variable` when the defining file is not
  loaded, even with a `(defvar some-mode)` forward declaration. Use
  `(with-current-buffer buf (bound-and-true-p some-mode))`.
- **`seq-position` with a TESTFN** calls it as `(funcall testfn ELT-OF-SEQ
  TARGET)`. Check the order before relying on it.
- **Column positions in `tabulated-list-format`.** Look a column up in the
  installed format. A second hand-kept list of names drifts as soon as
  extension columns are inserted. The sorter is built before
  the format is installed, so look the index up on first use.
- **Renaming a helper changes indentation** of aligned continuation lines.
  Run the project's indentation check after mechanical renames.
- **Tabs.** Old files may indent with tabs. `expand -t 8 file` converts
  them without moving anything visually. An indentation checker that only
  compares depth does not catch them.
- **`(process-live-p nil)` asks about the current buffer's process.** A
  guard such as `(and proc (process-live-p proc))` is needed, not
  defensive noise.
- **Hook errors are already reported.** Core hooks run through an
  isolating runner, so `ignore-errors` inside a subscriber only hides the
  warning the user would have seen.
- **A test file without `provide`** cannot be required. Check every test
  file ends with `(provide 'x-test)`.
- **`cl-defun` fixtures** can tell "passed nil" from "not passed" with
  `&key (field nil field-p)`. Use that so an explicit nil builds the
  matching state, and a fixture never builds a state the real code would
  not write.
- **Unused requires appear after inlining.** After removing helpers, grep
  each file for the prefixes it requires (`cl-`, `seq-`, `subr-x`
  functions, `map` patterns) and drop the requires nothing uses.
- **Connections and leases.** A connection shared through buffer roles,
  kill-query cascades and disposer closures can usually become simpler.
  The long-lived buffers hold it, and other code opens it lazily and
  closes it when idle. Check that connect and disconnect hooks still fire
  the way their subscribers expect, such as a lock taken on connect and
  released on disconnect.
