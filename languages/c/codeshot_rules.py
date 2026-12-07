# Highlighting rules for scripts/codeshot.py.
EXTENSIONS = (".c", ".h")
COMMENT = ("//", "/*", "* ", "*/")
KEYWORDS = r"(?<!#)\b(if|else|for|while|do|switch|case|default|return|break|continue|goto|struct|union|enum|typedef|static|extern|const|volatile|inline|sizeof)\b"
TYPES = r"\b(void|char|short|int|long|float|double|signed|unsigned|bool|[a-z_][a-z0-9_]*_t)\b"
MACRO = r"(^\s*#\s*[a-z]+|\b[A-Z][A-Z0-9_]{2,}\b)"
# Non-static function definitions at column 0 are gold. Static
# functions, type definitions, and macros are green.
PRIMARY_DEF = r"^(?!static\b|typedef\b|struct\b|enum\b|union\b|return\b)[A-Za-z_][\w\s*]*\b\w+\s*\([^;]*$"
SECONDARY_DEF = r"^static\b.*\(|^(struct|enum|union|typedef)\b|^#\s*define\b"
ERR = r"\b(errno|perror|abort)\b|\bexit\s*\(\s*[1-9E]|\bgoto\s+\w*(err|fail|out)|\breturn\s+(-1|NULL)\b|fprintf\s*\(\s*stderr"
TEST = r"^(void\s+test_\w*\s*\(|START_TEST\b)"
