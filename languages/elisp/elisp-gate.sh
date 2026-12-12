#!/usr/bin/env bash
# Mechanical gate for Emacs Lisp review.  Always runs in a clean Emacs.
set -uo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
exec emacs -Q --batch -l "$DIR/elisp-gate.el" -- "$@"
