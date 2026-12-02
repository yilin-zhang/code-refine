# Highlighting rules for scripts/codeshot.py.  `kw`, `types` and `macro`
# are applied to HTML-escaped text; the line patterns to the raw line.
EXTENSIONS = (".el",)
COMMENT = ";"
KW = r"(?<=\()(let\*?|if|when|unless|cond|pcase|pcase-let\*?|dolist|while|progn|lambda|setq|and|or|not)\b"
TYPES = r"(:[a-z][a-z0-9-]*)"
MACRO = r"(#&#x27;[a-z][a-z0-9-]*)"
DEFN = r"^\(def(un|macro|subst)\b"
FDEF = r"^\((defvar|defcustom|defface|defconst|defgroup|define-)"
ERR = r"\b(user-error|condition-case|ignore-errors|display-warning|signal)\b|\(error "
TEST = r"^\(ert-deftest"
