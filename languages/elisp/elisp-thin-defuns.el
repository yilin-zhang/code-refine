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
;; first.  The list is a starting point: judge every line by hand.

(require 'cl-lib)

(defun elisp-thin-defuns--body (form)
  "Return FORM's body without docstring, `interactive' and `declare'."
  (let ((body (nthcdr 3 form)))
    (when (and (stringp (car body)) (cdr body))
      (setq body (cdr body)))
    (while (memq (car-safe (car body)) '(interactive declare))
      (setq body (cdr body)))
    body))

(defun elisp-thin-defuns--plain-call-p (form)
  "Return non-nil when FORM calls a function, not a macro or special form."
  (and (consp form)
       (symbolp (car form))
       (not (special-form-p (car form)))
       (not (macrop (car form)))
       (not (eq (car form) 'lambda))))

(defun elisp-thin-defuns--simple-arg-p (arg)
  "Return non-nil when ARG is a constant, a variable or a flat call."
  (or (atom arg)
      (memq (car arg) '(quote function))
      (and (elisp-thin-defuns--plain-call-p arg)
           (cl-every (lambda (x) (or (atom x) (memq (car-safe x) '(quote function))))
                     (cdr arg)))))

(defun elisp-thin-defuns--shape (body)
  "Classify BODY as `call', `form' or `-'."
  (cond
   ((/= (length body) 1) '-)
   ((and (elisp-thin-defuns--plain-call-p (car body))
         (cl-every #'elisp-thin-defuns--simple-arg-p (cdar body)))
    'call)
   (t 'form)))

(defun elisp-thin-defuns--test-file-p (file)
  (or (string-match-p "/tests?/" file)
      (string-match-p "-tests?\\.el\\'" file)))

(defun elisp-thin-defuns--count (name text)
  "Count mentions of symbol NAME in TEXT."
  (let ((re (concat "\\_<" (regexp-quote name) "\\_>"))
        (n 0) (start 0))
    (while (string-match re text start)
      (setq n (1+ n) start (match-end 0)))
    n))

(defun elisp-thin-defuns ()
  "Entry point for batch use; see the file commentary."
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
                (when (and (eq (car-safe form) 'defun)
                           (string-match-p "--" (symbol-name (nth 1 form))))
                  (let* ((name (symbol-name (nth 1 form)))
                         (uses (1- (elisp-thin-defuns--count name src-text)))
                         (body (elisp-thin-defuns--body form))
                         (shape (elisp-thin-defuns--shape body))
                         (lines (count-lines start (point))))
                    (when (or (<= uses 2) (eq shape 'call))
                      (push (list (file-name-nondirectory file) name uses
                                  (elisp-thin-defuns--count name test-text)
                                  lines shape
                                  (if (eq shape '-) ""
                                    (truncate-string-to-width
                                     (prin1-to-string (car body)) 90)))
                            rows))))))
          (end-of-file nil))))
    (setq rows (sort rows (lambda (a b)
                            (or (< (nth 2 a) (nth 2 b))
                                (and (= (nth 2 a) (nth 2 b))
                                     (< (nth 4 a) (nth 4 b)))))))
    (dolist (row rows)
      (princ (mapconcat (lambda (x) (format "%s" x)) row "\t"))
      (terpri))))

;;; elisp-thin-defuns.el ends here
