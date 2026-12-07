# Highlighting rules for scripts/codeshot.py.
EXTENSIONS = (".py", ".pyi")
COMMENT = "#"
KEYWORDS = r"\b(def|class|return|if|elif|else|for|while|try|except|finally|with|as|import|from|yield|lambda|raise|pass|break|continue|and|or|not|in|is|None|True|False|async|await|global|nonlocal|match|case)\b"
TYPES = r"\b([A-Z][A-Za-z0-9_]+)\b"
MACRO = r"(@[A-Za-z_][\w.]*)"
# Definitions without a leading underscore are gold. Private defs and
# module constants are green.
PRIMARY_DEF = r"^\s*((async\s+)?def|class)\s+[A-Za-z]"
SECONDARY_DEF = r"^\s*(async\s+)?def\s+_|^[A-Z_][A-Z0-9_]*\s*(:[^=]*)?="
ERR = r"\b(raise|except|try|finally)\b"
TEST = r"^(class\s+Test|(async\s+)?def\s+test_)"
