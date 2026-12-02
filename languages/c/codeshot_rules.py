# Highlighting rules for scripts/codeshot.py.  KW, TYPES and MACRO are
# applied to HTML-escaped text; the line patterns to the raw line.
EXTENSIONS = (".c", ".h")
COMMENT = ("//", "/*", "* ", "*/")
KW = r"(?<!#)\b(if|else|for|while|do|switch|case|default|return|break|continue|goto|struct|union|enum|typedef|static|extern|const|volatile|inline|sizeof)\b"
TYPES = r"\b(void|char|short|int|long|float|double|signed|unsigned|bool|[a-z_][a-z0-9_]*_t)\b"
MACRO = r"(^\s*#\s*[a-z]+|\b[A-Z][A-Z0-9_]{2,}\b)"
# Public: a function definition at column 0 that is not static.  Static
# functions, type definitions and macros are green.
DEFN = r"^(?!static\b|typedef\b|struct\b|enum\b|union\b|return\b)[A-Za-z_][\w\s*]*\b\w+\s*\([^;]*$"
FDEF = r"^static\b.*\(|^(struct|enum|union|typedef)\b|^#\s*define\b"
ERR = r"\b(errno|perror|abort)\b|\bexit\s*\(\s*[1-9E]|\bgoto\s+\w*(err|fail|out)|\breturn\s+(-1|NULL)\b|fprintf\s*\(\s*stderr"
TEST = r"^(void\s+test_\w*\s*\(|START_TEST\b)"
