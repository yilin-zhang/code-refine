# Confirmed Elisp failure modes

Every entry here was observed in real code and reproduced. Keep it that way:
add a case only after you have run it, and record the reproduction. Speculative
entries make the catalogue less useful, not more.

The initial entries come from a five-round review of one ~2,600-line
LLM-authored package (Emacs 30.2). That is a small sample; treat the categories
as confirmed and the relative frequencies as unknown.

---

## 1. Invented or misremembered API

### 1.1 `read-eval` — Common Lisp leaking into Elisp

```elisp
(defvar read-eval)                 ; appeases the byte-compiler
(let ((read-eval nil)) (read (current-buffer)))
```

Emacs has no `read-eval`; that is Common Lisp's `*read-eval*`.

```elisp
(list (boundp 'read-eval) (special-variable-p 'read-eval))  ; => (nil nil)
(read-from-string "(1 #.(+ 2 3))")   ; => (invalid-read-syntax "#.")
```

Three failures compounded: the binding did nothing, `(defvar read-eval)`
permanently gagged the one mechanism that would have caught it, and an
accompanying test passed vacuously (see 4.1). Also pollutes the global
namespace with an unprefixed special variable.

**Detection:** `elisp-gate.sh`, check `invented-symbol`.

**Rule:** a valueless `defvar` or a `declare-function` is a promise that a
symbol exists elsewhere. Verify the promise; never use it to quiet a warning.

### 1.2 Sibling names to check by hand

`*print-length*` / `*read-eval*` style names, `cl-` functions assumed to be
autoloaded without `(require 'cl-lib)`, and functions from other editors.
`fboundp` in `emacs -Q` settles all of them in seconds.

---

## 2. Reimplementing the standard library

| Hand-rolled | Already exists |
| --- | --- |
| `(lambda (a b) (string-lessp (symbol-name a) (symbol-name b)))` | `string-lessp` accepts symbols directly |
| `read-char-choice` spelling out "(y or n, default n)" | `y-or-n-p` (and it honors `use-short-answers`) |
| `(and (proper-list-p x) (cl-evenp (length x)))` | `proper-list-p` returns the length |
| `cl-labels` recursion over `directory-files` | explicit worklist, or `directory-files-recursively` with a predicate |
| `while` + flag variable + outer `let` | `cl-loop ... return`, or `catch`/`throw` |
| `save-selected-window` + `select-window` | `with-selected-window` |
| manual plist filtering | `map-delete` |
| `(sort (copy-sequence xs) (lambda (a b) (pred (car a) (car b))))` | `seq-sort-by` |
| deriving a data-editing buffer from `emacs-lisp-mode` | `lisp-data-mode` (Emacs 28+) |
| a test failing when an optional package is absent | `(skip-unless (require 'foo nil t))` |

Verify each claim before asserting it; several of these read as folklore until
you actually evaluate them.

```elisp
(sort '(:zed :alpha :mid) #'string-lessp)   ; => (:alpha :mid :zed)
(keywordp (intern ":x"))                    ; => t  (so a keywordp guard after
                                            ;        intern is dead code)
```

---

## 3. Emacs runtime semantics

These are the entries that require the **configured** Emacs. Each was invisible
under `emacs -Q`.

### 3.1 Bare-string `header-line-format` breaks other packages

```elisp
(define-derived-mode foo-mode emacs-lisp-mode "Foo"
  (setq-local header-line-format " C-c C-c save   C-c C-k cancel "))
```

A string is a legal mode-line construct, but packages conventionally *push*
onto these variables. The derived-mode body runs **before** the inherited mode
hooks, so any such package sees the string:

```elisp
(with-temp-buffer
  (emacs-lisp-mode)
  (setq-local header-line-format " test ")
  (breadcrumb-local-mode 1))
;; => (wrong-type-argument listp " test ")
```

**Fix:** wrap in a list. **Detection:** check `mode-line-string`.

### 3.2 Inheriting a whole hook chain by accident

Same case: deriving a three-line metadata buffer from `emacs-lisp-mode` pulls
in the entire `prog-mode-hook` chain — in one real configuration that was
flycheck, jinx, corfu, whitespace, breadcrumb, outline, rainbow-delimiters,
tempel — plus `emacs-lisp-mode-hook`. `lisp-data-mode` exists for buffers that
hold Lisp *data*.

**Rule:** picking a parent mode is picking every hook that mode inherits.
Enumerate them with `(symbol-value 'prog-mode-hook)` in the target Emacs.

### 3.3 Text-property boundaries off by one

```elisp
(or (get-text-property (point) 'my-tag)
    (and (> (point) (point-min))
         (get-text-property (1- (point)) 'my-tag)))   ; point *after* the span
```

The `(1- (point))` branch makes "just past the object" count as "on the
object". Routed through `org-open-at-point-functions`, that stole `C-c C-o`
from an Org link immediately following the tag:

```elisp
;; "@{foo}[[https://example.com][link]]", point on the "["
(my--text-tag-at-point)   ; => "foo"   (should be nil)
```

A range-checked scan is both shorter and correct:

```elisp
(cl-loop while (re-search-forward regexp (line-end-position) t)
         when (<= (match-beginning 0) position (1- (match-end 0)))
         return (match-string-no-properties 1))
```

**Rule:** any at-point predicate needs an explicit range test. Test the first
character, the last character, and the character immediately after.

### 3.4 Position arithmetic without `widen`

`(goto-char (point-min))` + `forward-line` lands wrong in a narrowed buffer.
Audit every stored line/column that is later replayed.

### 3.5 `delete-window` inside `kill-buffer-hook`

Signals when the window is a frame's only window, and an error in that hook
aborts the kill. `kill-buffer` already removes the buffer's windows.

### 3.6 Checks that need the right syntax table

`forward-comment` uses the current syntax table, so it does **not** skip `;`
comments in a `with-temp-buffer` (fundamental-mode). Bind
`lisp-data-mode-syntax-table` explicitly. This bit a reviewer's suggested fix,
not just the original code — check your own suggestions before proposing them
(see Review discipline in README.md).

---

## 4. Test dishonesty

### 4.1 The vacuous test

```elisp
(ert-deftest reader-disables-read-time-evaluation ()
  (write-file ".db" "#.(progn (setq triggered t) '(:version 1))")
  (should-error (read-database))
  (should-not triggered))
```

Passes whether or not the protection exists: `should-error` succeeds because
`#.` is `invalid-read-syntax`, and `triggered` stays nil because the form is
never evaluated. Deleting every line of the "protection" leaves it green.

**Test:** delete the feature; if the test stays green, the test is decoration.

### 4.2 Passing only on the author's machine

```elisp
(require 'markdown-mode)   ; not in Package-Requires
```

"All tests pass" was true in the author's Emacs and false in `emacs -Q`, where
the whole `ert-deftest` errored — taking unrelated assertions in the same test
down with it.

**Fixes:** `(skip-unless (require 'markdown-mode nil t))`, one concern per
`ert-deftest`, and `declare-function` for the compiler.

**Detection:** check `test-dependency`, plus the two-environment run
(see README.md).

### 4.3 Untested rejection branches

A command whose purpose is validating hand-edited input, with only a happy-path
test. Every `user-error` branch is unverified, and so is the guarantee that
rejected input leaves the stored data untouched.

---

## 5. Defensive bloat

- The same value validated on read, on set, and on write.
- Checks that cannot fail: `(unless (keywordp (intern (concat ":" s))) ...)`.
- Loop-invariant checks inside the loop — whether a regexp has a capture group
  is a configuration-time question, not a per-match one.
- Erroring from a font-lock matcher: fontification runs inside redisplay, so
  the error is swallowed or spams, and never points at the real cause.
- `(_rendered (validate x))` in a `let*` purely for the side effect.

**Counter-rule:** validate at the trust boundary (data read from disk, input
typed by a user) and let internal calls trust their callers.

**But:** defense in depth is not automatically redundant. Before proposing
removal, map each layer to the specific window it guards. In one rename
implementation an occurrence signature, a file fingerprint, and a per-file
replacement count looked redundant but covered three distinct TOCTOU windows —
mtime granularity is often a whole second, which only the count could catch.

---

## 6. Structure

- Stacked `let*` forms with no code between them; `let*` is already sequential.
- Guards written as compound expressions in the condition slot of `unless`
  rather than as a named predicate plus an early return. Extracting the
  predicate without then flattening the guard changes nothing.
- Cleanup duplicated across the success path and the error path instead of one
  `unwind-protect` covering both.
- Buffer-local state spread across many parallel `defvar-local`s for a single
  feature; the coordination rules then live nowhere.
- Write-only buffer-locals: `setq` in one place, never read. Grep each one.

Measure rather than assert. A short script counting maximum paren depth per
`defun` turns "this feels nested" into a ranked list, and most Emacs core
functions sit at 6–7.
