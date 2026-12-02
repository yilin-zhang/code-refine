# Highlighting rules for scripts/codeshot.py.  KW, TYPES and MACRO are
# applied to HTML-escaped text; the line patterns to the raw line.
EXTENSIONS = (".sh", ".bash", ".zsh", ".bats")
COMMENT = "#"
KW = r"\b(if|then|else|elif|fi|for|while|until|do|done|case|esac|function|return|local|export|readonly|declare|in|select|shift|source)\b"
TYPES = r"(\$\{?[A-Za-z_][A-Za-z0-9_]*\}?|\$[0-9@#?*!])"
# Public: a function name without a leading underscore.  Global
# assignments in capitals count as top-level forms.
DEFN = r"^\s*(function\s+)?[A-Za-z][\w:.-]*\s*\(\)|^\s*function\s+[A-Za-z]"
FDEF = r"^\s*(function\s+)?_[\w:.-]*\s*\(\)|^(readonly |export |declare -\w+ )?[A-Z_][A-Z0-9_]*="
ERR = r"\bexit\s+[1-9]|\btrap\b|>&2|\|\|\s*(return|exit|die)\b|\bset\s+-\w*e"
TEST = r"^@test\b"
