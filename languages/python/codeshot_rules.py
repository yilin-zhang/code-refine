# Highlighting rules for scripts/codeshot.py.  KW, TYPES and MACRO are
# applied to HTML-escaped text; the line patterns to the raw line.
EXTENSIONS = (".py", ".pyi")
COMMENT = "#"
KW = r"\b(def|class|return|if|elif|else|for|while|try|except|finally|with|as|import|from|yield|lambda|raise|pass|break|continue|and|or|not|in|is|None|True|False|async|await|global|nonlocal|match|case)\b"
TYPES = r"\b([A-Z][A-Za-z0-9_]+)\b"
MACRO = r"(@[A-Za-z_][\w.]*)"
# Public: a name without a leading underscore.  Module constants count as
# top-level forms.
DEFN = r"^\s*((async\s+)?def|class)\s+[A-Za-z]"
FDEF = r"^\s*(async\s+)?def\s+_|^[A-Z_][A-Z0-9_]*\s*(:[^=]*)?="
ERR = r"\b(raise|except|try|finally)\b"
TEST = r"^(class\s+Test|(async\s+)?def\s+test_)"
