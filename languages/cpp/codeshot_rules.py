# Highlighting rules for scripts/codeshot.py.
EXTENSIONS = (".cc", ".cpp", ".cxx", ".hh", ".hpp", ".hxx")
COMMENT = ("//", "/*", "* ", "*/")
KEYWORDS = r"(?<!#)\b(if|else|for|while|do|switch|case|default|return|break|continue|goto|struct|union|enum|typedef|static|extern|const|constexpr|volatile|inline|sizeof|class|namespace|template|typename|public|private|protected|virtual|override|final|new|delete|try|catch|throw|using|auto|nullptr|this|operator|noexcept)\b"
TYPES = r"\b(void|char|short|int|long|float|double|signed|unsigned|bool|std|[a-z_][a-z0-9_]*_t|[A-Z][A-Za-z0-9]*[a-z][A-Za-z0-9]*)\b"
MACRO = r"(^\s*#\s*[a-z]+|\b[A-Z][A-Z0-9_]{2,}\b)"
# Class definitions and non-static functions at column 0, including
# out-of-line methods, are gold. Access sections are not tracked per
# line.
PRIMARY_DEF = r"^(class|struct)\s+\w+[^;]*$|^(?!static\b|typedef\b|enum\b|union\b|return\b|namespace\b|template\b|using\b)[A-Za-z_][\w\s*&:<>,]*\b[\w~]+\s*\([^;]*$"
SECONDARY_DEF = r"^static\b.*\(|^(enum|union|typedef|using|namespace|template)\b|^#\s*define\b"
ERR = r"\b(throw|catch|try|abort|perror|errno)\b|std::cerr"
TEST = r"^(TEST|TEST_F|TEST_P|TEST_CASE|SCENARIO)\s*\("
