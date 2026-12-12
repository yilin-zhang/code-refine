;;; elisp-gate.el --- Mechanical gate for Emacs Lisp review -*- lexical-binding: t; -*-

;; This file is free software distributed under the GNU General Public
;; License, version 3 or (at your option) any later version.

;;; Commentary:

;; Runs the machine-decidable half of an Emacs Lisp review and prints one
;; finding per line as FILE:LINE: [CHECK] MESSAGE.
;;
;; Meant to be run from a clean Emacs (`emacs -Q --batch').  Byte-compiler
;; output is redirected to a temporary directory, so the reviewed package
;; never gains a stray .elc file.
;;
;; Usage:
;;
;;   emacs -Q --batch -l elisp-gate.el -- DIR-OR-FILE...
;;
;; Exit status is 1 when any finding was printed, 0 otherwise.

;;; Code:

(require 'bytecomp)
(require 'checkdoc)
(require 'cl-lib)
(require 'seq)

(defvar elisp-gate-findings 0
  "Number of findings printed so far.")

(defvar elisp-gate-files nil
  "Emacs Lisp files under review.")

(defvar elisp-gate-prefixes nil
  "Symbol name prefixes owned by the package under review.")

(defvar elisp-gate-root default-directory
  "Directory findings are reported relative to.
Captured once, because `default-directory' is buffer-local and the checks
run in several different buffers.")

(defun elisp-gate-report (file line check format &rest arguments)
  "Print one finding for FILE at LINE from CHECK using FORMAT and ARGUMENTS."
  (cl-incf elisp-gate-findings)
  (princ (format "%s:%s: [%s] %s\n"
                 (file-relative-name file elisp-gate-root)
                 (or line 1)
                 check
                 (apply #'format format arguments))))

(defun elisp-gate-collect-files (targets)
  "Return the Emacs Lisp files named by TARGETS."
  (seq-uniq
   (seq-mapcat
    (lambda (target)
      (cond
       ((file-directory-p target)
        (directory-files-recursively target "\\.el\\'"))
       ((string-suffix-p ".el" target) (list (expand-file-name target)))
       (t nil)))
    targets)))

(defun elisp-gate-test-file-p (file)
  "Return non-nil when FILE looks like a test file."
  (string-match-p "\\(?:^\\|/\\)\\(?:tests?/\\|[^/]*-tests?\\.el\\'\\)" file))

(defun elisp-gate-prefix-p (symbol)
  "Return non-nil when SYMBOL belongs to the package under review."
  (let ((name (symbol-name symbol)))
    (seq-some (lambda (prefix) (string-prefix-p prefix name))
              elisp-gate-prefixes)))

(defun elisp-gate-compute-prefixes (files)
  "Return the feature-name prefixes provided by FILES."
  (seq-uniq
   (seq-keep
    (lambda (file)
      (let ((base (file-name-base file)))
        (unless (elisp-gate-test-file-p file)
          ;; "tagaria-core" and "tagaria" both own the "tagaria-" prefix.
          (concat (car (split-string base "-")) "-"))))
    files)))

;;;; Form-level checks

(defun elisp-gate-map-top-level (file function)
  "Call FUNCTION with each top-level form in FILE and its line number.
`forward-comment' needs a Lisp syntax table to recognize `;', otherwise
every form is attributed to the line of the preceding comment block."
  (with-temp-buffer
    (insert-file-contents file)
    (goto-char (point-min))
    (with-syntax-table lisp-data-mode-syntax-table
      (condition-case nil
          (while t
            (forward-comment (buffer-size))
            (let ((line (line-number-at-pos)))
              (funcall function (read (current-buffer)) line)))
        (end-of-file nil)
        ;; A malformed file is reported by `check-parens' instead.
        (invalid-read-syntax nil)))))

(defun elisp-gate-scan-declarations (file)
  "Collect valueless defvars and declare-functions in FILE.
Return a list of (KIND SYMBOL LINE)."
  (let (declarations)
    (elisp-gate-map-top-level
     file
     (lambda (form line)
       (when (consp form)
         (pcase form
           (`(defvar ,(and symbol (pred symbolp)))
            (push (list 'variable symbol line nil) declarations))
           (`(declare-function ,(and symbol (pred symbolp))
              ,(and library (pred stringp)) . ,_)
            (push (list 'function symbol line library) declarations))))))
    (nreverse declarations)))

(defun elisp-gate-scan-requires (file)
  "Return each (FEATURE . LINE) required unconditionally by FILE."
  (let (requires)
    (elisp-gate-map-top-level
     file
     (lambda (form line)
       (pcase form
         (`(require (quote ,(and feature (pred symbolp))))
          (push (cons feature line) requires))
         (`(require (quote ,(and feature (pred symbolp))) . ,_)
          (push (cons feature line) requires)))))
    (nreverse requires)))

;;;; Checks

(defun elisp-gate-check-parens (file)
  "Report unbalanced parentheses in FILE."
  (with-temp-buffer
    (insert-file-contents file)
    (emacs-lisp-mode)
    (condition-case error
        (check-parens)
      (error
       (elisp-gate-report file (line-number-at-pos)
                          "parens" "%s" (error-message-string error))))))

(defun elisp-gate-check-byte-compile (file destination)
  "Byte-compile FILE into DESTINATION and report every warning."
  (let* ((byte-compile-dest-file-function
          (lambda (source)
            (expand-file-name (concat (file-name-nondirectory source) "c")
                              destination)))
         (byte-compile-warnings t)
         (log-buffer (get-buffer-create byte-compile-log-buffer)))
    (with-current-buffer log-buffer (erase-buffer))
    (byte-compile-file file)
    (with-current-buffer log-buffer
      (goto-char (point-min))
      (while (re-search-forward "^\\(.*\\):\\([0-9]+\\):[0-9]+: \\(.*\\)$"
                                nil t)
        (elisp-gate-report file (string-to-number (match-string 2))
                           "byte-compile" "%s" (match-string 3))))))

(defun elisp-gate-check-checkdoc (file)
  "Report checkdoc findings in FILE.
`checkdoc-error' inserts into `checkdoc-diagnostic-buffer' unless that
variable names \"*warn*\", so point it at a buffer we can read back."
  (let ((log " *elisp-gate-checkdoc*")
        (source (find-file-noselect file)))
    (with-current-buffer (get-buffer-create log)
      ;; checkdoc puts its diagnostic buffer into a read-only mode.
      (let ((inhibit-read-only t)) (erase-buffer)))
    (unwind-protect
        (with-current-buffer source
          (let ((checkdoc-diagnostic-buffer log)
                (checkdoc-autofix-flag 'never)
                (checkdoc-spellcheck-documentation-flag nil))
            (ignore-errors (checkdoc-current-buffer t))))
      (kill-buffer source))
    (with-current-buffer log
      (goto-char (point-min))
      (while (re-search-forward "^[^ \n][^\n]*?:\\([0-9]+\\): \\(.*\\)$" nil t)
        (elisp-gate-report file (string-to-number (match-string 1))
                           "checkdoc" "%s" (match-string 2))))))

(defun elisp-gate-check-line-length (file)
  "Report lines in FILE longer than 80 columns."
  (with-temp-buffer
    (insert-file-contents file)
    (goto-char (point-min))
    (while (not (eobp))
      (let ((columns (- (line-end-position) (line-beginning-position))))
        (when (> columns 80)
          (elisp-gate-report file (line-number-at-pos)
                             "line-length" "line is %d columns" columns)))
      (forward-line 1))))

(defun elisp-gate-owning-library (symbol)
  "Return a library that could plausibly define SYMBOL, or nil.
Tries successively longer dash-separated prefixes of SYMBOL's name, so
`url-http-response-status' resolves through \"url\" while `read-eval'
resolves through nothing."
  (let ((parts (split-string (symbol-name symbol) "-"))
        (seen nil)
        (found nil))
    (while (and parts (not found))
      (setq seen (if seen (concat seen "-" (car parts)) (car parts))
            parts (cdr parts))
      (when (locate-library seen)
        (setq found seen)))
    found))

(defun elisp-gate-check-invented-symbols (file)
  "Report declarations in FILE naming symbols that do not exist.

This is the highest-value check in the gate.  A valueless `defvar' or a
`declare-function' silences the byte-compiler, so when the named symbol
does not exist anywhere the declaration has converted a loud error into
invisible dead code.  Misremembered Common Lisp names such as `read-eval'
land here.

A declaration is only reported when no installed library could plausibly
supply the symbol; declarations covering an optional third-party package
that simply is not installed are left alone."
  (pcase-dolist (`(,kind ,symbol ,line ,library)
                 (elisp-gate-scan-declarations file))
    (let* ((label (if (eq kind 'variable) "Variable" "Function"))
           (knownp (lambda ()
                     (if (eq kind 'variable) (boundp symbol)
                       (fboundp symbol))))
           (declared (and library (not (string-empty-p library)) library))
           (source (or declared (elisp-gate-owning-library symbol))))
      (cond
       ((elisp-gate-prefix-p symbol))
       ((funcall knownp))
       ;; A declaration naming an absent library is either a real optional
       ;; dependency or a fabricated one, and nothing here can tell them
       ;; apart.  Say so instead of guessing in either direction.
       ((and declared (not (locate-library declared)))
        (elisp-gate-report
         file line "unverified-declaration"
         (concat "%s `%s' is declared from `%s', which is not installed, so "
                 "the name cannot be checked -- confirm by hand that both "
                 "the library and the %s really exist")
         label symbol declared (downcase label)))
       ((null source)
        (elisp-gate-report
         file line "invented-symbol"
         (concat "%s `%s' is declared, but no such %s exists and no library "
                 "could supply it -- misremembered from Common Lisp or "
                 "another editor?  The declaration is silencing the "
                 "byte-compiler for a symbol that is not real")
         label symbol (downcase label)))
       (t
        (ignore-errors (load source nil t t))
        (unless (funcall knownp)
          (elisp-gate-report
           file line "invented-symbol"
           "%s `%s' is declared, but library `%s' does not define it"
           label symbol source)))))))

(defun elisp-gate-check-test-dependencies (file)
  "Report third-party features FILE requires without guarding them.

A test that hard-requires a package outside `Package-Requires' passes on
the author's configured Emacs and fails on everyone else's."
  (when (elisp-gate-test-file-p file)
    (let ((guarded (with-temp-buffer
                     (insert-file-contents file)
                     (goto-char (point-min))
                     (re-search-forward "skip-unless" nil t))))
      (pcase-dolist (`(,feature . ,line) (elisp-gate-scan-requires file))
        (unless (or (elisp-gate-prefix-p feature)
                    (locate-library (symbol-name feature)))
          (elisp-gate-report
           file line "test-dependency"
           (concat "`%s' is not available in `emacs -Q'%s; guard it with "
                   "(skip-unless (require '%s nil t)) so a clean Emacs "
                   "skips instead of failing")
           feature
           (if guarded " (this file uses skip-unless elsewhere)" "")
           feature))))))

(defun elisp-gate-check-mode-line-strings (file)
  "Report bare-string assignments to mode-line constructs in FILE.

A string is a legal mode-line construct, but packages conventionally push
onto these variables, so a bare string makes any such package signal
`wrong-type-argument listp'."
  (with-temp-buffer
    (insert-file-contents file)
    (goto-char (point-min))
    (while (re-search-forward
            (concat "(setq\\(?:-local\\|-default\\)?[ \t\n]+"
                    "\\(header-line-format\\|mode-line-format\\)[ \t\n]+\"")
            nil t)
      (elisp-gate-report
       file (line-number-at-pos (match-beginning 0)) "mode-line-string"
       (concat "`%s' is set to a bare string; wrap it in a list so other "
               "packages can push onto it")
       (match-string 1)))))

;;;; Driver

(defun elisp-gate-load-package (files)
  "Load FILES so later checks see the symbols the package really defines."
  (dolist (file files)
    (add-to-list 'load-path (file-name-directory file)))
  ;; Two passes: file order is not dependency order.
  (dotimes (_ 2)
    (dolist (file files)
      (unless (elisp-gate-test-file-p file)
        (ignore-errors (load file nil t t))))))

(defun elisp-gate-run (targets)
  "Run every gate check over TARGETS and return the finding count."
  (let ((files (elisp-gate-collect-files targets))
        (destination (make-temp-file "elisp-gate-" t)))
    (unless files
      (error "No Emacs Lisp files found in %S" targets))
    (setq elisp-gate-files files
          elisp-gate-prefixes (elisp-gate-compute-prefixes files))
    (unwind-protect
        (progn
          (elisp-gate-load-package files)
          (dolist (file files)
            (elisp-gate-check-parens file)
            (elisp-gate-check-byte-compile file destination)
            (elisp-gate-check-checkdoc file)
            (elisp-gate-check-invented-symbols file)
            (elisp-gate-check-test-dependencies file)
            (elisp-gate-check-mode-line-strings file)
            (elisp-gate-check-line-length file)))
      (delete-directory destination t))
    elisp-gate-findings))

(let ((targets (cdr (member "--" command-line-args))))
  (elisp-gate-run (or targets (list default-directory)))
  (if (zerop elisp-gate-findings)
      (princ "elisp-gate: clean\n")
    (princ (format "elisp-gate: %d finding(s)\n" elisp-gate-findings)))
  (kill-emacs (if (zerop elisp-gate-findings) 0 1)))

;;; elisp-gate.el ends here
