# Highlighting rules for scripts/codeshot.py.
EXTENSIONS = (".el",)
COMMENT = ";"
KEYWORDS = r"(?<=\()(let\*?|if|when|unless|cond|pcase|pcase-let\*?|dolist|while|progn|lambda|setq|and|or|not)\b"
TYPES = r"(:[a-z][a-z0-9-]*)"
MACRO = r"(#&#x27;[a-z][a-z0-9-]*)"
PRIMARY_DEF = r"^\(def(un|macro|subst)\b"
SECONDARY_DEF = r"^\((defvar|defcustom|defface|defconst|defgroup|define-)"
ERR = r"\b(user-error|condition-case|ignore-errors|display-warning|signal)\b|\(error "
TEST = r"^\(ert-deftest"
