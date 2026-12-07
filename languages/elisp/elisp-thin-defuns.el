;;; elisp-thin-defuns.el --- List internal defuns that may not earn a name  -*- lexical-binding: t; -*-

;; Usage:
;;   emacs --batch -Q -l elisp-thin-defuns.el -f elisp-thin-defuns FILE...
;;
;; FILE... are the package's .el files.  Files under a tests/ directory
;; or named *-test.el are read for usage counts only.
;;
;; For every internal defun (a name containing "--") it prints one
;; tab-separated line:
;;
;;   FILE  NAME  USES  TEST-USES  LINES  SHAPE  BODY
;;
;; USES counts mentions in the source files other than the definition,
;; TEST-USES mentions in the test files.  SHAPE is `call' when the body
;; is one call to a function with simple arguments (a forwarder),
;; `form' when the body is one other form, and `-' otherwise.  Only
;; defuns with USES <= 2 or SHAPE `call' are printed, most suspicious
;; first.  The list is a starting point.  Judge every line by hand.

(require 'cl-lib)

(cl-defstruct (elisp-thin-defuns--row (:type list))
  file name uses test-uses lines shape body)

(defun elisp-thin-defuns--body (form)
  "Return FORM's body without docstring, `interactive', and `declare'."
  (pcase-let ((`(,_ ,_ ,_ . ,body) form))
    (when (and (stringp (car body)) (cdr body))
      (setq body (cdr body)))
    (while (memq (car-safe (car body)) '(interactive declare))
      (setq body (cdr body)))
    body))

(defun elisp-thin-defuns--plain-call-p (form)
  "Return non-nil when FORM is a plain function call."
  (when (consp form)
    (let ((head (car form)))
      (and (symbolp head)
           (not (special-form-p head))
           (not (macrop head))))))

(defun elisp-thin-defuns--simple-arg-p (arg)
  "Return non-nil when ARG is a constant, a variable, or a flat call."
  (or (atom arg)
      (memq (car arg) '(quote function))
      (and (elisp-thin-defuns--plain-call-p arg)
           (cl-every (lambda (x) (or (atom x) (memq (car x) '(quote function))))
                     (cdr arg)))))

(defun elisp-thin-defuns--shape (body)
  "Classify BODY as `call', `form', or `-'."
  (pcase body
    (`(,expr)
     (if (and (elisp-thin-defuns--plain-call-p expr)
              (cl-every #'elisp-thin-defuns--simple-arg-p (cdr expr)))
         'call
       'form))
    (_ '-)))

(defun elisp-thin-defuns--test-file-p (file)
  "Return non-nil when FILE looks like a test file."
  (or (string-match-p "/tests?/" file)
      (string-match-p "-tests?\\.el\\'" file)))

(defun elisp-thin-defuns--count (name text)
  "Count mentions of symbol NAME in TEXT."
  (let ((regexp (concat "\\_<" (regexp-quote name) "\\_>"))
        (count 0)
        (start 0))
    (while (string-match regexp text start)
      (setq count (1+ count)
            start (match-end 0)))
    count))

(defun elisp-thin-defuns ()
  "Entry point for batch use.  See the file commentary."
  (let* ((files (mapcar #'expand-file-name command-line-args-left))
         (sources (cl-remove-if #'elisp-thin-defuns--test-file-p files))
         (tests (cl-remove-if-not #'elisp-thin-defuns--test-file-p files))
         (read-text (lambda (f) (with-temp-buffer
                                  (insert-file-contents f)
                                  (buffer-string))))
         (src-text (mapconcat read-text sources "\n"))
         (test-text (mapconcat read-text tests "\n"))
         rows)
    (setq command-line-args-left nil)
    (dolist (file sources)
      (with-temp-buffer
        (insert-file-contents file)
        (emacs-lisp-mode)
        (goto-char (point-min))
        (condition-case nil
            (while t
              (let* ((start (progn (forward-comment (buffer-size)) (point)))
                     (form (read (current-buffer))))
                (pcase form
                  (`(defun ,(and (pred symbolp) sym) . ,_)
                   (let ((name (symbol-name sym)))
                     (when (string-match-p "--" name)
                       (let* ((uses (1- (elisp-thin-defuns--count name src-text)))
                              (body (elisp-thin-defuns--body form))
                              (shape (elisp-thin-defuns--shape body))
                              (lines (count-lines start (point))))
                         (when (or (<= uses 2) (eq shape 'call))
                           (push (make-elisp-thin-defuns--row
                                  :file (file-name-nondirectory file)
                                  :name name
                                  :uses uses
                                  :test-uses (elisp-thin-defuns--count name test-text)
                                  :lines lines
                                  :shape shape
                                  :body (if (eq shape '-) ""
                                          (truncate-string-to-width
                                           (prin1-to-string (car body)) 90)))
                                 rows)))))))))
          (end-of-file nil))))
    (setq rows
          (sort rows
                (lambda (a b)
                  (let ((uses-a (elisp-thin-defuns--row-uses a))
                        (uses-b (elisp-thin-defuns--row-uses b)))
                    (or (< uses-a uses-b)
                        (and (= uses-a uses-b)
                             (< (elisp-thin-defuns--row-lines a)
                                (elisp-thin-defuns--row-lines b))))))))
    (dolist (row rows)
      (princ (mapconcat (lambda (x) (format "%s" x)) row "\t"))
      (terpri))))

;;; elisp-thin-defuns.el ends here
