# Highlighting rules for scripts/codeshot.py.
EXTENSIONS = (".sh", ".bash", ".zsh", ".bats")
COMMENT = "#"
KEYWORDS = r"\b(if|then|else|elif|fi|for|while|until|do|done|case|esac|function|return|local|export|readonly|declare|in|select|shift|source)\b"
TYPES = r"(\$\{?[A-Za-z_][A-Za-z0-9_]*\}?|\$[0-9@#?*!])"
# Functions without a leading underscore are gold. Private functions and
# global uppercase assignments are green.
PRIMARY_DEF = r"^\s*(function\s+)?[A-Za-z][\w:.-]*\s*\(\)|^\s*function\s+[A-Za-z]"
SECONDARY_DEF = r"^\s*(function\s+)?_[\w:.-]*\s*\(\)|^(readonly |export |declare -\w+ )?[A-Z_][A-Z0-9_]*="
ERR = r"\bexit\s+[1-9]|\btrap\b|>&2|\|\|\s*(return|exit|die)\b|\bset\s+-\w*e"
TEST = r"^@test\b"
